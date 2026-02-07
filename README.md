# PRA COREP Reporting Assistant - Prototype

## Overview
A minimal prototype for LLM-assisted PRA COREP reporting, focusing on COREP C 01.00 (Own Funds) template with key fields: ordinary shares, retained earnings, and CET1 total.

## Setup
1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Run the application:
   ```
   streamlit run app.py
   ```

## Features
- Natural language input for COREP queries
- Mock LLM processing (replace with actual LLM API)
- Basic validation rules
- COREP table display
- Audit trail with regulatory references

## Scope Limitations
- Only COREP C 01.00 template
- Three key fields only
- Mock LLM implementation
- Basic validation rules
- Simplified regulatory text

## Next Steps
- Integrate actual LLM API
- Expand to more COREP fields
- Enhanced validation logic
- Production-ready error handling