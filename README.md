# ZYPHORA — AI-Powered Criminal Network Analysis System

## Overview

ZYPHORA is an AI-powered criminal network analysis system designed to help investigators explore relationships between criminal entities and identify unusual network patterns.

The system processes structured crime-related data and provides searchable criminal profiles, relationship analysis, network visualization, community detection, risk indicators, and machine-learning-based anomaly detection.

## Problem

Criminal information can be fragmented across different records and sources, making it difficult to manually identify hidden relationships between individuals, cases, phones, vehicles, and locations.

ZYPHORA addresses this problem by converting relationship data into a network that can be explored and analyzed through a web-based interface.

## Key Features

- Criminal profile investigation
- Case investigation
- Phone investigation
- Vehicle investigation
- Location investigation
- Criminal relationship mapping
- Network visualization
- Community detection
- Degree-based network analysis
- Network risk assessment
- AI-based anomaly detection
- Investigation reports

## AI / Machine Learning

ZYPHORA uses **Isolation Forest**, an unsupervised machine-learning algorithm for anomaly detection.

The model uses graph-derived features including:

- Degree
- Average Neighbor Degree
- Clustering Coefficient

The system converts the model output into a 0–100 prototype anomaly score for easier interpretation.

> The anomaly score indicates an unusual network pattern. It is not a probability of criminal activity or a determination of guilt.

## Technology Stack

### Backend
- Python
- Flask
- Pandas
- NetworkX
- Scikit-learn

### Frontend
- HTML
- CSS
- JavaScript

## System Architecture

```text
Crime Dataset
      |
      v
Pandas Data Processing
      |
      v
Flask Backend / APIs
      |
      +-------------------+
      |                   |
      v                   v
Investigation        Network Analysis
                         |
                         v
                  NetworkX Graph
                         |
                  +------+------+
                  |             |
                  v             v
             Communities    Graph Features
                                |
                                v
                         Isolation Forest
                                |
                                v
                         Anomaly Score
                  |
                  v
             JSON Response
                  |
                  v
          Web-based Dashboard
