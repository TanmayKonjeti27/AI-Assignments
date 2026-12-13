# AI Vacation Planner

## Objective
Integrate the custom Food Ontology, predefined Wine Ontology and a destination knowledge base to generate a feasible, low-cost itinerary based on budget, days, dietary preferences, cuisine and interests.

## Methodology
User preferences → query food knowledge base → infer parent classes → choose destination → enumerate transport, hotel and food alternatives → check budget and duration → rank feasible plans by total cost.

## Hierarchical decomposition
Plan Vacation is divided into Select Destination, Arrange Transport, Arrange Stay, Select Food and Schedule Activities. Each task is refined into concrete choices. This is a simplified hierarchical decomposition and finite constrained search, not a general-purpose HTN planner.

## Execution
From the repository root:

```bash
pip install -r requirements.txt
python food_ontology/fetch_ontologies.py
python vacation_planner/planner.py --budget 10000 --days 3 --diet vegetarian --cuisine indian --interest beach
```

The local food planner also runs without internet or downloaded ontologies. Wine pairing metadata is displayed only if the corresponding individual is present in a downloaded original ontology. Wine is optional reference information and is not part of the cost or schedule.

## Example
Goa, Bus, Budget Hotel, Veg Biryani, Beach visit / Sightseeing / Local market. Total: INR 7150; remaining: INR 2850.

## Assumptions
One traveller, round-trip transport cost, two nights for a three-day trip, three meals per day at the selected dish price. Demo activities are scheduled in listed order; this dataset supports up to three days. Prices, availability and local food options are illustrative, not live data. No bookings are made. Inference is limited to subclass inheritance, not full OWL DL reasoning. The destination knowledge base is a separate JSON file and can be extended.

## Reference
Russell and Norvig, Artificial Intelligence: A Modern Approach, first edition, Chapters 8–12, particularly basic planning representations, hierarchical decomposition and resource constraints.
