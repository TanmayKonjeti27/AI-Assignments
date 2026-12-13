"""Download original W3C dependencies without changing their contents."""
from pathlib import Path
from urllib.request import urlopen
from rdflib import Graph

BASE = 'https://www.w3.org/TR/2004/REC-owl-guide-20040210/'
folder = Path(__file__).resolve().parent / 'imports'
folder.mkdir(exist_ok=True)
for name in ('food', 'wine'):
    with urlopen(BASE + name + '.rdf', timeout=30) as response:
        data = response.read()
    Graph().parse(data=data, format='xml')
    (folder / (name + '.rdf')).write_bytes(data)
    print('Saved', name + '.rdf')
