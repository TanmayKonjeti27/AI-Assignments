
""""
Colab Link:https://colab.research.google.com/drive/1hscBD2gYt0YQv-pSm6nrFUk6ZwybxkS2#scrollTo=9wjQswstHtdI
"""

!pip install pgmpy

from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination


# Create Bayesian Network
model = DiscreteBayesianNetwork([
    ("StudyHours", "Result"),
    ("Attendance", "Result"),
    ("PreviousPerformance", "Result")
])


# Prior probability of Study Hours
cpd_study = TabularCPD(
    variable="StudyHours",
    variable_card=2,
    values=[
        [0.6],
        [0.4]
    ],
    state_names={
        "StudyHours": ["High", "Low"]
    }
)


# Prior probability of Attendance
cpd_attendance = TabularCPD(
    variable="Attendance",
    variable_card=2,
    values=[
        [0.7],
        [0.3]
    ],
    state_names={
        "Attendance": ["Good", "Poor"]
    }
)


# Prior probability of Previous Performance
cpd_previous = TabularCPD(
    variable="PreviousPerformance",
    variable_card=2,
    values=[
        [0.5],
        [0.5]
    ],
    state_names={
        "PreviousPerformance": ["Good", "Poor"]
    }
)


# Conditional Probability Table of Result
cpd_result = TabularCPD(
    variable="Result",
    variable_card=2,
    values=[
        [0.95, 0.85, 0.80, 0.65,
         0.75, 0.55, 0.45, 0.20],

        [0.05, 0.15, 0.20, 0.35,
         0.25, 0.45, 0.55, 0.80]
    ],
    evidence=[
        "StudyHours",
        "Attendance",
        "PreviousPerformance"
    ],
    evidence_card=[2, 2, 2],
    state_names={
        "Result": ["Pass", "Fail"],
        "StudyHours": ["High", "Low"],
        "Attendance": ["Good", "Poor"],
        "PreviousPerformance": ["Good", "Poor"]
    }
)


# Add CPDs to the network
model.add_cpds(
    cpd_study,
    cpd_attendance,
    cpd_previous,
    cpd_result
)


# Check the model
print("Model Valid:", model.check_model())


# Display network structure
print("\nBayesian Network Structure:")
print("Nodes:", list(model.nodes()))
print("Edges:", list(model.edges()))


# Perform inference
inference = VariableElimination(model)


# Test Case 1
print("\nTEST CASE 1")
result = inference.query(
    variables=["Result"],
    evidence={
        "StudyHours": "High",
        "Attendance": "Good",
        "PreviousPerformance": "Good"
    }
)

print(result)


# Test Case 2
print("\nTEST CASE 2")
result = inference.query(
    variables=["Result"],
    evidence={
        "StudyHours": "Low",
        "Attendance": "Poor",
        "PreviousPerformance": "Poor"
    }
)

print(result)


# Test Case 3
print("\nTEST CASE 3")
result = inference.query(
    variables=["Result"],
    evidence={
        "StudyHours": "High",
        "Attendance": "Good"
    }
)

print(result)


# Display pass and fail probabilities
print("\nFINAL PROBABILITIES")

pass_probability = result.values[0] * 100
fail_probability = result.values[1] * 100

print("Pass Probability:", round(pass_probability, 2), "%")
print("Fail Probability:", round(fail_probability, 2), "%")
