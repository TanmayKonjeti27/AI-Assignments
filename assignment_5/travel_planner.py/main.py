
# AI Based Travel Planner

# Knowledge Base of Tourist Places
places = {
    "Hyderabad": [
        {
            "name": "Charminar",
            "category": "Historical",
            "cost": 50,
            "food": "Hyderabadi Biryani"
        },
        {
            "name": "Golconda Fort",
            "category": "Historical",
            "cost": 100,
            "food": "Haleem"
        },
        {
            "name": "Hussain Sagar",
            "category": "Nature",
            "cost": 100,
            "food": "Dosa"
        },
        {
            "name": "Ramoji Film City",
            "category": "Entertainment",
            "cost": 1500,
            "food": "South Indian Meals"
        }
    ],

    "Delhi": [
        {
            "name": "Red Fort",
            "category": "Historical",
            "cost": 100,
            "food": "Chole Bhature"
        },
        {
            "name": "India Gate",
            "category": "Nature",
            "cost": 0,
            "food": "Street Food"
        },
        {
            "name": "Qutub Minar",
            "category": "Historical",
            "cost": 40,
            "food": "Paratha"
        },
        {
            "name": "National Science Centre",
            "category": "Entertainment",
            "cost": 70,
            "food": "North Indian Meals"
        }
    ],

    "Bangalore": [
        {
            "name": "Lalbagh Botanical Garden",
            "category": "Nature",
            "cost": 50,
            "food": "Masala Dosa"
        },
        {
            "name": "Bangalore Palace",
            "category": "Historical",
            "cost": 250,
            "food": "Idli"
        },
        {
            "name": "Wonderla",
            "category": "Entertainment",
            "cost": 1200,
            "food": "South Indian Meals"
        }
    ]
}


# Food Recommendation Knowledge Base
food_kb = {
    "Historical": ["Traditional Local Food", "Biryani"],
    "Nature": ["South Indian Food", "Fresh Juice"],
    "Entertainment": ["Snacks", "South Indian Meals"]
}


# Travel Planner Function
def travel_planner(city, preference, budget, days):

    if city not in places:
        print("City Not Available in Knowledge Base")
        return

    print("\n========== AI TRAVEL PLANNER ==========")
    print("City:", city)
    print("Preference:", preference)
    print("Budget:", budget)
    print("Days:", days)

    recommendations = []

    for place in places[city]:
        if preference == "Any" or place["category"] == preference:
            recommendations.append(place)

    if not recommendations:
        print("No places found for this preference")
        return

    total_cost = 0
    selected_places = []

    print("\n----- RECOMMENDED TOURIST PLACES -----")

    for place in recommendations:
        if total_cost + place["cost"] <= budget:
            selected_places.append(place)
            total_cost += place["cost"]

            print("\nPlace:", place["name"])
            print("Category:", place["category"])
            print("Entry Cost: Rs.", place["cost"])
            print("Recommended Food:", place["food"])

    if not selected_places:
        print("No places available within the budget")
        return

    print("\n----- PERSONALIZED TRAVEL PLAN -----")

    for i, place in enumerate(selected_places):
        day = (i % days) + 1

        print("Day", day, ":", place["name"])
        print("Food Recommendation:", place["food"])

    print("\n----- COST ASSESSMENT -----")
    print("Total Places:", len(selected_places))
    print("Total Entry Cost: Rs.", total_cost)
    print("Remaining Budget: Rs.", budget - total_cost)

    print("\nTravel Plan Generated Successfully!")


# Execute Travel Planner
city = "Hyderabad"
preference = "Historical"
budget = 1000
days = 2

travel_planner(city, preference, budget, days)
