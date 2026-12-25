
# Twiggy Genie - System Architecture

## 1. Architecture Overview

Twiggy Genie is a conversational AI food ordering assistant built using a client-server architecture.

The frontend communicates with a FastAPI backend, which handles food recommendations, dataset queries, cart management and simulated order processing.

## 2. Architecture Diagram

    User
      |
      v
    Web Interface (HTML, CSS, JavaScript)
      |
      v
    FastAPI Backend
      |
      |-- Natural Language Command Processing
      |-- Google Gemini AI
      |-- Restaurant and Dish Datasets
      |-- Cart Management
      |-- Order Confirmation
      |
      v
    Response to User

## 3. Frontend Layer

File: index.html

Responsibilities:

- Accept user messages.
- Send requests to the backend.
- Display food recommendations.
- Display cart and order responses.
- Provide a conversational user interface.

## 4. Backend Layer

File: main.py

The FastAPI backend handles:

- Restaurant search.
- Dish search.
- Menu retrieval.
- Dietary and budget filtering.
- Cart operations.
- Order validation.
- AI-powered recommendations.

## 5. AI Integration

Google Gemini AI generates food recommendations using the provided restaurant and dish datasets.

The prompt instructs the AI to:

- Use only the available food dataset.
- Consider user preferences and budget.
- Include dish IDs, prices and ratings.
- Avoid inventing dishes or prices.
- Return a maximum of five recommendations.

Transactional operations are handled by backend functions rather than relying on AI-generated responses.

## 6. Data Layer

The application uses local JSON datasets.

- restaurants.json: Restaurant information and availability.
- dishes.json: Dish information, prices and dietary attributes.

The datasets are loaded when the application starts.

## 7. Request Processing Flow

1. The user enters a message.
2. The frontend sends a request to the /chat endpoint.
3. The backend checks for supported cart or order commands.
4. Recognized commands are processed using Python functions.
5. Other messages are forwarded to Gemini AI for recommendations.
6. The response is returned to the frontend.

## 8. Cart Management

The cart is maintained in an in-memory Python list.

Each cart item contains:

- Dish ID
- Dish name
- Quantity
- Unit price
- Total price

The backend validates quantities and dish IDs before updating the cart.

## 9. Order Management

Order processing uses two stages:

1. Place order: Store a snapshot of the current cart.
2. Confirm order: Validate the cart against the stored snapshot.

The backend checks restaurant availability before completing the simulated order.

After successful confirmation, the cart and pending order are cleared.

## 10. API Security and Validation

- The Gemini API key is loaded from an environment variable.
- The .env file is excluded from Git.
- Invalid quantities and dish IDs are rejected.
- Order confirmation requires a matching cart snapshot.
- Restaurant availability is validated.

## 11. Testing Architecture

File: test_app.py

Automated testing uses Pytest and FastAPI TestClient.

The test suite covers:

- Server availability
- Empty cart
- Adding items
- Removing items
- Invalid quantities
- Invalid dish IDs
- Confirmation without placing an order
- Successful order confirmation
- Cart modification validation

Test results: 9 passed, 0 failed.

## 12. Deployment Architecture

The application is designed to run using a Uvicorn ASGI server.

Required deployment components:

- Python hosting environment
- Application source code
- requirements.txt
- Restaurant and dish datasets
- GEMINI_API_KEY environment variable

The frontend and backend are served by the same FastAPI application.

## 13. Design Decisions

- FastAPI provides lightweight API development.
- JSON datasets simplify prototype development.
- Gemini AI supports conversational food discovery.
- Deterministic backend functions handle cart and order operations.
- Environment variables separate credentials from source code.

## 14. Current Limitations

- Cart and pending order state are shared in memory.
- Data is not persisted across server restarts.
- No user authentication or session isolation.
- Orders are simulated without real payments.
- AI recommendations depend on external API availability.
- Malformed commands require improved handling.

## 15. Future Improvements

- Persistent database integration
- Individual user sessions
- User authentication
- Payment integration
- Improved command processing
- Real-time restaurant availability
- Delivery tracking
- Improved scalability

## 16. Developer

Paidi Neeraj
