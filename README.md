# IKS – Ayurveda Dosha Classification

## About the Project

**IKS Ayurveda Dosha Classification** is a project based on the **Indian Knowledge System (IKS)** that uses Ayurvedic concepts to classify a user's symptoms into one of the three primary Doshas: **Vata, Pitta, and Kapha**.

The project follows a **rule-based classification approach**, where predefined Ayurvedic symptoms and their associated Doshas are used to determine the most likely Dosha based on the user's input.

## Key Idea

The system takes a natural-language description of symptoms from the user, identifies the relevant symptoms, and matches them with predefined Dosha rules.

```text
User Input
    ↓
Symptom Identification
    ↓
Match with Ayurvedic Rules
    ↓
Calculate Dosha Scores
    ↓
Vata / Pitta / Kapha
```

## Doshas

### Vata

Associated with qualities such as movement, dryness, and irregularity.

Example symptoms:

* Dryness
* Constipation
* Gas and bloating
* Restlessness
* Irregular sleep

### Pitta

Associated with heat, metabolism, and transformation.

Example symptoms:

* Acidity
* Excessive thirst
* Body heat
* Excessive sweating
* Irritability

### Kapha

Associated with stability, heaviness, and structure.

Example symptoms:

* Heaviness
* Excessive sleep
* Sluggishness
* Congestion
* Slow digestion

## Rule-Based Classification

Each symptom is associated with one or more Doshas. When a user provides multiple symptoms, the system matches them against the rules and calculates a score for each Dosha.

For example:

```text
Input:
"I have acidity, excessive thirst and feel very hot."

Vata  → 0
Pitta → 3
Kapha → 0

Result → Pitta
```

## Purpose

The purpose of this project is to explore how **traditional Ayurvedic knowledge can be structured into computational rules** and used in a simple software-based classification system.

It demonstrates the application of **Indian Knowledge Systems with modern technologies such as rule-based processing and NLP**.

## Disclaimer

This project is developed for **educational and academic purposes only**. The classification should not be considered a medical diagnosis or professional Ayurvedic consultation.
