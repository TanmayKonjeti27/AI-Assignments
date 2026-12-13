"""Knowledge-based vacation planner with subclass inference and constrained search."""
import argparse
import json
from itertools import product
from pathlib import Path
from rdflib import Graph, Namespace, RDF, RDFS

HERE = Path(__file__).resolve().parent
FOOD_DIR = HERE.parent / 'food_ontology'
F = Namespace('http://example.org/vacation-food#')
W = Namespace('http://www.w3.org/TR/2004/REC-owl-guide-20040210/wine#')


def load_kb():
    kb = Graph().parse(FOOD_DIR / 'food.owl', format='xml')
    imported = Graph()
    for name in ('food', 'wine'):
        path = FOOD_DIR / 'imports' / (name + '.rdf')
        if path.exists():
            imported.parse(path, format='xml')
    kb += imported
    return kb, imported


def meals(kb, imported, diet, cuisine):
    target = {'vegetarian': F.VegetarianFood,
              'nonvegetarian': F.NonVegetarianFood,
              'any': F.Food}[diet]
    options = []
    # Forward inference: follow the transitive subclass hierarchy.
    for dish, price in kb.subject_objects(F.hasPrice):
        classes = set(kb.objects(dish, RDF.type))
        ancestors = set(classes)
        for cls in classes:
            ancestors.update(kb.transitive_objects(cls, RDFS.subClassOf))
        if target not in ancestors:
            continue
        actual = str(kb.value(dish, F.hasCuisine)).lower()
        if cuisine != 'any' and actual != cuisine:
            continue
        # Only report wine individuals actually present in the imported KB.
        pairings = []
        for wine in kb.objects(dish, F.pairsWithWine):
            if any(imported.triples((wine, RDF.type, None))):
                pairings.append({'name': str(wine).split('#')[-1],
                                 'maker': str(imported.value(wine, W.hasMaker) or 'Unknown').split('#')[-1]})
        options.append({'name': str(kb.value(dish, RDFS.label)),
                        'price': int(price), 'pairings': pairings})
    return sorted(options, key=lambda m: (m['price'], m['name']))


def plan(budget, days, diet, cuisine, interest):
    if budget <= 0 or days <= 0:
        raise ValueError('Budget and days must be positive.')
    kb, imported = load_kb()
    foods = meals(kb, imported, diet, cuisine)
    destinations = json.loads((HERE / 'destinations.json').read_text())
    candidates = []
    for d in destinations:
        if interest != 'any' and d['interest'] != interest:
            continue
        # One distinct activity per day in this small example KB.
        if days > len(d['activities']):
            continue
        activities = d['activities'][:days]
        for transport, hotel, food in product(d['transport'], d['hotels'], foods):
            costs = {'transport': d['transport'][transport],
                     'hotel': d['hotels'][hotel] * (days - 1),
                     'food': food['price'] * 3 * days,
                     'activities': sum(a[1] for a in activities)}
            total = sum(costs.values())
            if total <= budget:
                candidates.append({'destination': d['name'], 'days': days,
                    'transport': transport, 'hotel': hotel, 'meal': food['name'],
                    'optional_wine_pairings': food['pairings'],
                    'itinerary': [{'day': i, 'activity': a[0]} for i, a in enumerate(activities, 1)],
                    'costs_INR': costs, 'total_INR': total, 'remaining_INR': budget-total})
    return min(candidates, key=lambda p: p['total_INR'], default=None)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--budget', type=int, default=10000)
    parser.add_argument('--days', type=int, default=3)
    parser.add_argument('--diet', choices=['vegetarian','nonvegetarian','any'], default='vegetarian')
    parser.add_argument('--cuisine', choices=['indian','continental','any'], default='indian')
    parser.add_argument('--interest', choices=['beach','nature','heritage','any'], default='beach')
    args = parser.parse_args()
    result = plan(**vars(args))
    print(json.dumps(result, indent=2) if result else 'No feasible plan. Adjust constraints or extend the knowledge base.')
