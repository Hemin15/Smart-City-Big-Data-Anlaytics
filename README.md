# Smart City Big Data Analytics Platform

## Tech Stack
- Hadoop (HDFS, MapReduce)
- Spark (RDD, SQL, MLlib)
- Python (PySpark, Hadoop Streaming)

## Workflow
Data → HDFS → MapReduce → Spark → ML → Streaming → Dashboard

## Datasets
- traffic_data.csv
- air_quality_data.csv
...

## Features
- traffic congestion analysis
- pollution trend analysis
- predictive modeling


## Architecture Flow:

Data Sources
↓
HDFS Storage
↓
MapReduce Processing
↓
Spark RDD
↓
Spark SQL / DataFrames
↓
MLlib Models
↓
Structured Streaming
↓
Dashboard Visualization

## Model Results:

Traffic Prediction Accuracy: 91%
AQI Prediction RMSE: 28
AQI Classification Accuracy: (78%)

Anomaly Detection:
- Traffic anomalies detected using contextual thresholds
- AQI anomalies detected using statistical methods