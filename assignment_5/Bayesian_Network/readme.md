# Student Performance Prediction Using Bayesian Networks

## 1. Introduction

This project implements a Bayesian Network to estimate student examination performance based on study hours, attendance, and previous academic performance.

A Bayesian Network is a probabilistic graphical model that represents relationships between variables using a directed acyclic graph (DAG).

It is used to reason under uncertainty and calculate probabilities based on available evidence.

## 2. Objective

- Understand Bayesian Network modelling.
- Represent a real-world problem using a Bayesian Network.
- Define prior and conditional probabilities.
- Perform probabilistic inference.
- Estimate the probability of passing or failing an examination.

## 3. Tools and Technologies

- Programming Language: Python
- Library: pgmpy
- IDE: Google Colab / Jupyter Notebook
- Inference Algorithm: Variable Elimination

## 4. Problem Description

The academic performance of a student depends on three factors:

1. Study Hours
2. Attendance
3. Previous Performance

The objective is to calculate the probability of the student passing or failing an examination.

## 5. Network Structure

The Bayesian Network contains four nodes:

- StudyHours
- Attendance
- PreviousPerformance
- Result

The directed edges are:

- StudyHours → Result
- Attendance → Result
- PreviousPerformance → Result

The three input variables influence the Result variable.

## 6. Probability Representation

The prior probabilities are:

- P(StudyHours = High) = 0.6
- P(StudyHours = Low) = 0.4
- P(Attendance = Good) = 0.7
- P(Attendance = Poor) = 0.3
- P(PreviousPerformance = Good) = 0.5
- P(PreviousPerformance = Poor) = 0.5

The conditional probability table defines the probability of passing or failing based on all three input variables.

## 7. Implementation

The project uses pgmpy to:

1. Create a Bayesian Network.
2. Define the nodes and directed edges.
3. Create Conditional Probability Tables (CPTs).
4. Add probability distributions to the model.
5. Validate the network using check_model().
6. Perform inference using Variable Elimination.
7. Display the probability of passing and failing.

## 8. Test Cases

| Test Case | Evidence | Expected Pass Probability |
|---|---|---:|
| 1 | High study, good attendance, good previous performance | 95% |
| 2 | Low study, poor attendance, poor previous performance | 20% |
| 3 | High study, good attendance, previous performance unknown | 90% |

## 9. Result

The Bayesian Network successfully calculates the probability of student performance using the given evidence.

The results demonstrate how Bayesian Networks handle uncertainty and estimate outcomes even when some information is unavailable.

## 10. Conclusion

This project demonstrates Bayesian Network modelling and probabilistic inference using Python and pgmpy.

Variable Elimination is used to calculate the probability of passing or failing based on the available evidence.

Bayesian Networks are useful in decision-making systems, medical diagnosis, risk analysis, prediction, and other applications involving uncertainty.

## 11. How to Run

1. Install Python.
2. Install pgmpy using:

   `pip install pgmpy`

3. Run the Python file:

   `python bayesian_network.py`

4. Observe the probabilities printed in the output.