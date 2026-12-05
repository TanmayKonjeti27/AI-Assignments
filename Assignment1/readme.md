# Simple Reflex Agent for Current AQI Classification with Rule-Based Next-Day AQI Prediction

**Project Domain:** Artificial Intelligence  
**Technology Used:** Python, Pandas, Streamlit  
**Dataset:** Indian Climate Dataset (2024–2025)

---

## 1. Introduction

Air Quality Index (AQI) is used to indicate how clean or polluted the air is and its possible effects on human health.

In this project, a **Simple Reflex Agent** is developed to monitor and classify air quality based on current environmental conditions. The agent uses predefined rules and considers factors such as temperature, humidity, rainfall, wind speed, and AQI.

The system also includes a simple rule-based method to predict whether the **next day's AQI may increase or decrease**. For example, low wind speed and high humidity may increase AQI, while rainfall may help reduce it.

The project is developed using **Python, Pandas, and Streamlit**, allowing users to select a state, city, and date and view the current environmental conditions, AQI category, temperature classification, and predicted next-day AQI.

## 2. Problem Statement

The problem addressed in this project is to develop an **AI-based Simple Reflex Agent** that observes current environmental conditions and applies predefined rules to classify the current AQI and temperature.

The system should provide understandable results based on the selected state, city, and date.

Additionally, the system is extended with a simple rule-based prediction module that uses current environmental conditions to estimate the possible AQI for the following day. Factors such as wind speed, humidity, and rainfall are considered in this prediction.

The proposed system aims to provide an interactive and easy-to-understand solution for **current AQI monitoring, environmental condition classification, and basic next-day AQI prediction** using predefined rules.

## 3. Objectives

The main objectives of this project are:

1. To develop a Simple Reflex Agent that makes decisions using predefined condition-action rules based on current environmental data.
2. To classify the current AQI into categories such as Good, Satisfactory, Moderate, Poor, Very Poor, and Severe.
3. To classify temperature as Cool, Mild, or Hot using predefined temperature conditions.
4. To use environmental factors such as humidity, rainfall, and wind speed as inputs for the agent's decision-making.
5. To predict the next day's AQI using a simple rule-based approach based on the current AQI and environmental conditions.
6. To demonstrate how a Simple Reflex Agent can be applied to a real-world environmental monitoring problem.

## 4. Simple Reflex Agent

A **Simple Reflex Agent** is an Artificial Intelligence agent that makes decisions based only on the current information it receives from the environment. It uses predefined **IF–THEN condition-action rules** and does not use memory of previous states.

### 4.1 General Structure

The general working of a Simple Reflex Agent is:

```text
        Environment
             |
             v
        Current Data
             |
             v
       Current Percept
             |
             v
          IF–THEN
            Rules
             |
             v
          Decision
```

### 4.2 Simple Reflex Agent in This Project

In this project, the Indian Climate Dataset (2024–2025) acts as the environment.

When the user selects a state, city, and date, the system retrieves the corresponding environmental data from the dataset.

The current percept includes:

- Temperature
- Humidity
- Rainfall
- Wind Speed
- AQI

The agent uses these current values to make decisions through predefined rules.

### 4.3 AQI Classification Rules

The current AQI is classified using the following rules:

| Condition | Classification |
|---|---|
| AQI ≤ 50 | Good |
| 50 < AQI ≤ 100 | Satisfactory |
| 100 < AQI ≤ 200 | Moderate |
| 200 < AQI ≤ 300 | Poor |
| 300 < AQI ≤ 400 | Very Poor |
| AQI > 400 | Severe |

**IF–THEN Representation:**

```text
IF AQI <= 50
THEN Good

IF AQI <= 100
THEN Satisfactory

IF AQI <= 200
THEN Moderate

IF AQI <= 300
THEN Poor

IF AQI <= 400
THEN Very Poor

IF AQI > 400
THEN Severe
```

### 4.4 Temperature Classification Rules

The temperature is classified using the following conditions:

| Condition | Classification |
|---|---|
| Temperature < 30°C | Cool |
| 30°C ≤ Temperature < 37°C | Mild |
| Temperature ≥ 37°C | Hot |

**IF–THEN Representation:**

```text
IF Temperature >= 37°C
THEN Hot

IF 30°C <= Temperature < 37°C
THEN Mild

IF Temperature < 30°C
THEN Cool
```

### 4.5 Next-Day AQI Prediction Rules

The project also uses simple rules to estimate the next day's AQI.

The prediction starts with the current AQI and adjusts it according to the current environmental conditions.

| Condition | Action |
|---|---|
| Wind Speed < 5 km/h | Increase AQI by 15 |
| Humidity > 70% | Increase AQI by 10 |
| Rainfall > 0 mm | Decrease AQI by 20 |

**IF–THEN Representation:**

```text
IF Wind Speed < 5 km/h
THEN Increase AQI by 15

IF Humidity > 70%
THEN Increase AQI by 10

IF Rainfall > 0 mm
THEN Decrease AQI by 20
```

If more than one condition is satisfied, all applicable rules are applied.

The final predicted AQI is restricted to the range of 0 to 500.

**Prediction Formula:**

```text
Predicted AQI = Current AQI
                + Wind Speed Adjustment
                + Humidity Adjustment
                - Rainfall Adjustment
```

### 4.6 Example of Next-Day AQI Prediction

Consider the following environmental conditions:

- Current AQI = 120
- Wind Speed = 3 km/h
- Humidity = 75%
- Rainfall = 0 mm

Applying the rules:

```text
Current AQI = 120

Low wind speed  → +15
High humidity   → +10
Rainfall        → No change

Predicted AQI = 120 + 15 + 10

Predicted AQI = 145
```

The predicted AQI is 145, which belongs to the **Moderate** category.

Therefore, the project demonstrates a Simple Reflex Agent by taking current environmental data as its percept, applying predefined rules, and producing AQI classification, temperature classification, and a simple rule-based next-day AQI prediction.

## 5. Overall Working of the System

The overall working of the proposed system is as follows:

1. The Indian Climate Dataset (2024–2025) is loaded using Pandas.
2. The user selects a state, city, and date through the Streamlit interface.
3. The system retrieves the corresponding environmental data.
4. The retrieved values form the current percept of the agent.
5. The agent applies predefined IF–THEN rules to classify AQI.
6. The temperature is classified as Cool, Mild, or Hot.
7. The next-day AQI is estimated using wind speed, humidity, and rainfall rules.
8. The system displays the current environmental conditions, classifications, predicted AQI, and triggered rules.

## 6. PEAS Description

PEAS stands for **Performance Measure, Environment, Actuators, and Sensors**. It is a framework used to describe the task environment of an intelligent agent.

### 6.1 Performance Measure

The performance measure describes how well the agent performs its task.

In our AQI system, the agent should:

- Correctly classify the current AQI.
- Correctly classify the temperature as Hot, Mild, or Cool.
- Provide clear and understandable results to the user.
- Give a reasonable rule-based estimation of the next day's AQI.

### 6.2 Environment

The environment is the surrounding situation in which the agent operates.

In this project, the environment consists of different Indian cities and their environmental conditions available in the Indian Climate Dataset (2024–2025).

The dataset contains information such as:

- State
- City
- Date
- Temperature
- Humidity
- Rainfall
- Wind Speed
- AQI

### 6.3 Actuators

Actuators are the components through which an agent produces an action or output.

In our project, the Streamlit application provides the output interface. It displays:

- Current AQI
- AQI category
- Temperature category
- Predicted next-day AQI
- Predicted AQI category
- Rules that were triggered

### 6.4 Sensors

Sensors are used by an agent to obtain information from the environment.

In our project, the agent obtains the following environmental information from the dataset:

- Temperature
- Humidity
- Rainfall
- Wind Speed
- AQI

These values form the current percept of the Simple Reflex Agent. The agent then applies predefined IF–THEN rules to these values and produces the appropriate output.

## 7. Conclusion

The project successfully demonstrates the application of a Simple Reflex Agent for environmental monitoring and AQI classification.

The agent uses current environmental conditions and predefined IF–THEN rules to classify AQI and temperature. It also estimates the next day's AQI using a rule-based approach that considers wind speed, humidity, and rainfall.

The Streamlit interface provides an interactive way for users to select a location and date and view the results.

This project demonstrates how a Simple Reflex Agent can be applied to a real-world problem involving environmental monitoring and basic decision-making under predefined conditions.

**Note:** The next-day AQI output is a rule-based estimate, not a scientifically validated AQI forecast. The prediction rules use simplified assumptions and would need real historical validation before being used for actual health or environmental decisions.