# Food Ontology Using Protégé

## Objective
Create a domain ontology for vacation food recommendations and reuse the original W3C Wine Ontology. The original W3C food and wine files are dependencies, not student-created files.

## Knowledge engineering
1. Identify the task: retrieve food by dietary category, cuisine and price.
2. Acquire domain knowledge: sample dishes and existing wine concepts.
3. Define classes, properties, facts and disjointness constraints.
4. Create individuals and links to existing wine individuals.
5. Query, reason and test.

## Files
- `food.owl`: custom ontology in RDF/XML, ready to open in Protégé.
- `food.ttl`: equivalent, readable Turtle source.
- `fetch_ontologies.py`: downloads the two unchanged W3C dependencies.

## Setup
From the repository root, install dependencies (`pip install -r requirements.txt`) and run `python food_ontology/fetch_ontologies.py`.
Open `food.owl` in Protégé. If imports do not resolve automatically, use Active Ontology > Ontology imports to map the original wine and food ontology IRIs to the downloaded RDF files in `imports/`. Do not substitute the custom ontology for the original W3C Food Ontology. Start a DL reasoner such as HermiT.

## Sample DL queries
- `VegetarianFood`: VegBiryani, PaneerTikka, VegetableSalad.
- `NonVegetarianFood`: GrilledChicken.
- `Food and (hasPrice some xsd:integer[<= 250])`: VegBiryani, VegetableSalad, ChocolateCake.

The class hierarchy infers that VegetableDish individuals belong to VegetarianFood. Missing dietary classification is not treated as proof of vegetarian status (open-world assumption).

## References
- Russell and Norvig, Artificial Intelligence: A Modern Approach, first edition (1995), Chapters 8–10: knowledge engineering, inference, description logics.
- W3C OWL Guide (2004): https://www.w3.org/TR/2004/REC-owl-guide-20040210/
- Sample prices and pairing links are illustrative, not official W3C facts.
