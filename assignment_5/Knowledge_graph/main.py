
knowledge_graph = [
    ("Ram", "studies", "Artificial Intelligence"),
    ("Ram", "studies", "Data Science"),
    ("Artificial Intelligence", "is_a", "Technology"),
    ("Data Science", "is_a", "Technology"),
    ("Python", "used_for", "Artificial Intelligence"),
    ("Python", "used_for", "Data Science"),
    ("Mahindra University", "offers", "Artificial Intelligence"),
    ("Mahindra University", "offers", "Data Science"),
    ("Ram", "studies_at", "Mahindra University")
]


def display_graph():
    print("\nKnowledge Graph:")
    for subject, relation, obj in knowledge_graph:
        print(subject, "--", relation, "-->", obj)


def find_subject(subject):
    print("\nInformation about:", subject)
    found = False

    for s, r, o in knowledge_graph:
        if s.lower() == subject.lower():
            print(s, "--", r, "-->", o)
            found = True

    if not found:
        print("No information found.")


def find_relation(relation):
    print("\nDetails for relation:", relation)
    found = False

    for s, r, o in knowledge_graph:
        if r.lower() == relation.lower():
            print(s, "--", r, "-->", o)
            found = True

    if not found:
        print("No matching relation found.")


def find_object(obj):
    print("\nInformation connected to:", obj)
    found = False

    for s, r, o in knowledge_graph:
        if o.lower() == obj.lower():
            print(s, "--", r, "-->", o)
            found = True

    if not found:
        print("No information found.")


def find_connection(subject, obj):
    print("\nChecking connection between", subject, "and", obj)
    found = False

    for s, r, o in knowledge_graph:
        if s.lower() == subject.lower() and o.lower() == obj.lower():
            print("Connection found:", s, "--", r, "-->", o)
            found = True

    if not found:
        print("No direct connection found.")


display_graph()

find_subject("Ram")
find_relation("used_for")
find_object("Technology")
find_connection("Tanmay", "Mahindra University")
