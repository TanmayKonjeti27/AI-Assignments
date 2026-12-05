# AI-Based Travel Planner

## Introduction

The AI-Based Travel Planner is a Python application designed to generate personalized travel recommendations using a predefined Knowledge Base.

The system recommends tourist places, food options and travel plans based on the user's selected city, interests, budget and number of travel days.

## Objectives

- Recommend tourist places based on user preferences.
- Provide food recommendations.
- Generate personalized travel itineraries.
- Estimate travel expenses.
- Suggest suitable places within the available budget.
- Reuse existing domain knowledge bases.

## Main Features

### 1. Tourist Place Recommendation
The system maintains information about tourist attractions in different cities, including their names, categories and entry costs.

### 2. Food Recommendation
The system recommends local food options based on the selected tourist places.

### 3. Personalized Tour Planning
The system generates a travel itinerary based on the user's interests and number of travel days.

### 4. Budget Assessment
The system calculates the total entry cost and remaining budget.

### 5. Knowledge Base
The application uses predefined Python dictionaries and lists to store information about tourist places and food recommendations.

## Technologies Used

- Python 3
- VS Code
- Python Dictionaries
- Python Lists

## Project Structure

```text
Assignment_2/
│
├── travel_planner.py
└── README.md
```

## How to Run

1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
python travel_planner.py
```

## Example Configuration

- City: Hyderabad
- Preference: Historical
- Budget: Rs. 1000
- Travel Duration: 2 Days

## Knowledge Base Used

The system maintains predefined information about:

- Tourist places
- Historical locations
- Nature destinations
- Entertainment destinations
- Food recommendations
- Entry costs

The knowledge is stored in Python dictionaries and used by the recommendation system.

## Conclusion

The AI-Based Travel Planner demonstrates how domain knowledge can be reused to generate personalized travel recommendations. It combines tourist information, food recommendations, itinerary generation and budget assessment to help users plan their trips efficiently.