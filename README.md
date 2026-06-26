# Adaptive Infra Stream Intelligence

## Overview
Real-time anomaly detection for infrastructure telemetry under drift conditions.

## Problem
Detect anomalies in streaming sensor data where distributions evolve over time.

## Methods
- Baseline: Rolling Z-score
- Improved: Isolation Forest + adaptive thresholding

## Run
pip install -r requirements.txt
python experiments/run_experiment.py