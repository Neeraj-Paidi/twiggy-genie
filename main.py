from fastapi import FastAPI
from pathlib import Path
import json

app = FastAPI(title="Twiggy Genie")

DATA = Path(__file__).parent / "data"

restaurants = json.loads(
    (DATA / "restaurants.json").read_text(encoding="utf-8")
)

dishes = json.loads(
    (DATA / "dishes.json").read_text(encoding="utf-8")
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Twiggy Genie",
        "restaurants": len(restaurants),
        "dishes": len(dishes)
    }

@app.get("/restaurants")
def search_restaurants(city: str = ""):
    return [
        r for r in restaurants
        if city.lower() in r.get("city", "").lower()
    ]

@app.get("/dishes")
def search_dishes(name: str = ""):
    return [
        d for d in dishes
        if name.lower() in d.get("name", "").lower()
    ]

@app.get("/menu/{restaurant_id}")
def get_menu(restaurant_id: str):
    return [
        d for d in dishes
        if d["restaurant_id"] == restaurant_id
    ]

@app.get("/filter-dishes")
def filter_dishes(
    veg_type: str = "",
    max_price: int = 1000,
    exclude_allergen: str = "",
    jain_only: bool = False
):
    return [
        d for d in dishes
        if (not veg_type or d["veg_type"] == veg_type)
        and d["price"] <= max_price
        and (
            not exclude_allergen
            or exclude_allergen not in d["allergens"]
        )
        and (not jain_only or d["jain_friendly"])
    ]

from fastapi import HTTPException

cart = []

@app.post("/cart/add")
def add_to_cart(dish_id: str, quantity: int = 1):
    if quantity < 1:
        raise HTTPException(400, "Invalid quantity")

    for d in dishes:
        if d["id"] == dish_id:
            item = {
                "dish_id": dish_id,
                "name": d["name"],
                "quantity": quantity,
                "price": d["price"],
                "total": d["price"] * quantity
            }
            for existing in cart:
                if existing["dish_id"] == dish_id:
                    existing["quantity"] += quantity
                    existing["total"] = existing["price"] * existing["quantity"]
                    return existing

            cart.append(item)
            return item

    raise HTTPException(404, "Dish not found")
def remove_from_cart(dish_id: str, quantity: int = 1):
    dish_id = dish_id.upper()

    if quantity <= 0:
        raise HTTPException(400, "Invalid quantity")

    for item in cart:
        if item["dish_id"] == dish_id:
            if quantity > item["quantity"]:
                raise HTTPException(400, "Insufficient quantity")

            item["quantity"] -= quantity
            item["total"] = item["price"] * item["quantity"]

            if item["quantity"] == 0:
                cart.remove(item)

            return {"reply": "Item removed successfully!"}

    raise HTTPException(404, "Item not found in cart")


@app.get("/cart")
def view_cart():
    return {
        "items": cart,
        "total": sum(item["total"] for item in cart)
    }

pending_order = None

@app.post("/order")
def place_order(confirm: bool = False):
    global pending_order

    if not cart:
        pending_order = None
        raise HTTPException(400, "Cart is empty")

    total = sum(item["total"] for item in cart)
    snapshot = [item.copy() for item in cart]

    if not confirm:
        pending_order = snapshot
        return {
            "message": "Please confirm your order",
            "total": total
        }

    if pending_order is None or pending_order != snapshot:
        pending_order = None
        raise HTTPException(400, "Please place your order first")

    for item in cart:
        dish = next(d for d in dishes if d["id"] == item["dish_id"])
        restaurant = next(r for r in restaurants if r["id"] == dish["restaurant_id"])

        if not restaurant["is_open"]:
            raise HTTPException(400, "Restaurant is closed")

    order = {
        "message": "Order placed successfully",
        "items": cart.copy(),
        "total": total
    }

    cart.clear()
    pending_order = None
    return order

import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

@app.post("/chat")
def chat(message: str):
    if message.strip().lower() == "place my order":
        return place_order(confirm=False)

    if message.strip().lower() == "confirm my order":
        return place_order(confirm=True)
    import re
    remove_match = re.fullmatch(
        r"remove (-?\d+) (D\d+)(?: from my cart)?",
        message.strip(),
        re.IGNORECASE
    )

    if remove_match:
        return remove_from_cart(
            remove_match.group(2),
            int(remove_match.group(1))
        )
    match = re.fullmatch(
        r"add (-?\d+) (.+?)(?: to my cart)?",
        message.strip(),
        re.IGNORECASE
    )

    if match:
        quantity = int(match.group(1))
        dish_name = match.group(2).strip()

        if re.fullmatch(r"D\d+", dish_name, re.IGNORECASE):
            return add_to_cart(dish_name.upper(), quantity)

        matches = [
            d for d in dishes
            if dish_name.lower() in d["name"].lower()
        ]

        if len(matches) == 1:
            return add_to_cart(matches[0]["id"], quantity)

        if len(matches) > 1:
            reply = "Multiple dishes found. Please choose:\n\n"

            for d in matches[:5]:
                reply += (
                    f"Dish Name: {d['name']}\n"
                    f"Dish ID: {d['id']}\n"
                    f"Price: Rs. {d['price']}\n\n"
                )

            reply += "Please use the dish ID to add your preferred dish."
            return {"reply": reply}

        raise HTTPException(404, "Dish not found")
    if message.strip().lower() in ["show my cart", "view cart", "show cart"]:
        return view_cart()
    food_data = {
        "restaurants": restaurants,
        "dishes": dishes
    }

    prompt = f"""
    You are Twiggy Genie, a food ordering assistant.

    Use only the food dataset below.
    Recommend dishes based on user preferences,
    budget, dietary needs and restaurant availability.

    Include dish name, dish ID, restaurant name,
    price and rating.

    Never invent dishes or prices.
    Do not claim to place orders.
Use simple plain text formatting.
Do not use Markdown tables, asterisks or backticks.
Show a maximum of 5 recommended dishes.
Display each dish in the following format:

Dish Name:
Dish ID:
Restaurant:
Price: Rs.
Rating:

Leave a blank line between each dish.
Keep responses short and user-friendly.
    Food dataset: {food_data}

    User message: {message}
    """

    response = client.models.generate_content(
        model="gemini-4-helium",
        contents=prompt
    )

    return {"reply": response.text}

from fastapi.responses import FileResponse
from pathlib import Path

@app.get("/ui")
def frontend():
    return FileResponse(
        Path(__file__).parent / "index.html"
    )