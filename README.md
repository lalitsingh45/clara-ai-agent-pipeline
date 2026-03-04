This pipeline demonstrates an automated system for converting demo call transcripts into structured Retell AI agent configurations with versioned onboarding updates.
# Clara AI Automation Pipeline

This project builds a zero-cost automation pipeline that converts demo call transcripts into Retell AI agent configurations.

## Pipeline A
Demo Call Transcript → Extract Account Memo → Generate Retell Agent Spec (v1)

## Pipeline B
Onboarding Transcript → Update Memo → Generate Agent Spec (v2)

## Tech Stack
Python
JSON Storage
VS Code

## Run

cd scripts
python run_pipeline.py

Outputs stored in outputs/accounts

## Versioning

v1 generated from demo calls  
v2 generated after onboarding updates

Demo Transcript
      │
      ▼
Data Extraction Script
      │
      ▼
Account Memo JSON
      │
      ▼
Agent Spec Generator
      │
      ▼
Store Output (v1)

Onboarding Transcript
      │
      ▼
Update Script
      │
      ▼
Updated Memo + Agent Spec
      │
      ▼
Version v2 + Changelog