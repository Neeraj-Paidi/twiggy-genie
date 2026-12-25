
# Twiggy Genie – AI Food Ordering Assistant

## 1. Project Overview

Twiggy Genie is an AI-powered food ordering assistant that allows users to discover restaurants, search for dishes, receive personalized food recommendations, manage their shopping cart and place simulated orders using natural language.

## 2. Project Objectives

- Simplify food discovery and ordering.
- Provide personalized food recommendations.
- Support budget and dietary preferences.
- Enable conversational cart management.
- Validate orders before confirmation.

## 3. Technologies Used

- Python
- FastAPI
- Google Gemini AI
- HTML, CSS and JavaScript
- JSON
- Uvicorn
- Pytest
- VS Code

## 4. Key Features

- Restaurant search by city
- Dish search by name
- Restaurant menu display
- Vegetarian and dietary filtering
- Budget-based recommendations
- Allergen exclusion
- Jain-friendly food filtering
- AI-powered food recommendations
- Add and remove cart items
- Automatic price calculation
- Order confirmation
- Restaurant availability validation
- Error handling
- Automated testing

## 5. System Architecture

User Interface
    |
FastAPI Backend
    |
    |-- Gemini AI
    |-- Restaurant Dataset
    |-- Dish Dataset
    |-- Cart Management
    |-- Order Management

## 6. Installation and Setup

### Install Dependencies

    pip install fastapi uvicorn google-genai python-dotenv pytest httpx

### Configure API Key

Create a .env file in the project directory.

    GEMINI_API_KEY=your_api_key_here

Never share or upload your actual API key.

### Start the Application

    python -m uvicorn main:app --reload

### Open the Application

    http://127.0.0.1:8000/ui

### API Documentation

    http://127.0.0.1:8000/docs

## 7. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Server information |
| GET | /restaurants | Search restaurants |
| GET | /dishes | Search dishes |
| GET | /menu/{restaurant_id} | Restaurant menu |
| GET | /filter-dishes | Filter dishes |
| POST | /cart/add | Add items |
| GET | /cart | View cart |
| POST | /order | Place or confirm order |
| POST | /chat | Conversational assistant |
| GET | /ui | User interface |

## 8. Example User Commands

- Suggest vegetarian food under Rs. 200
- Recommend Jain-friendly dishes
- Add 2 D0522 to my cart
- Remove 1 D0522 from my cart
- Show my cart
- Place my order
- Confirm my order

## 9. Automated Testing

Run the automated test suite using:

    python -m pytest test_app.py -v

| Test Scenario | Result |
|---|---|
| Server connection | Passed |
| Empty cart | Passed |
| Add item | Passed |
| Remove item | Passed |
| Invalid quantity | Passed |
| Invalid dish ID | Passed |
| Confirmation without placing order | Passed |
| Successful order | Passed |
| Cart modification validation | Passed |

Total Tests: 9

Passed: 9

Failed: 0

## 10. Security

- API credentials are stored in environment variables.
- Invalid quantities and dish IDs are validated.
- Orders require confirmation.
- Restaurant availability is checked before order completion.

## 11. Current Limitations

- Cart data is stored in memory.
- Orders are simulated.
- No real payment gateway integration.
- No individual user authentication.
- AI recommendations require internet connectivity.
- Malformed natural-language commands need improved error handling.

## 12. Future Enhancements

- Database integration
- User registration and login
- Order history
- Payment gateway integration
- Voice-based ordering
- Improved natural language understanding
- Real-time delivery tracking
- Cloud deployment

## 13. Conclusion

Twiggy Genie demonstrates the integration of artificial intelligence with a food ordering system. It combines conversational recommendations, structured food data, cart management and order validation to provide a user-friendly food ordering experience.

## 14. Developer

Developed by Paidi Neeraj.
