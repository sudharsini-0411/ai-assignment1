import streamlit as st
import pandas as pd
import json
from typing import Dict, List, Tuple

# Mock LLM function (replace with actual LLM API call)
def query_llm(question: str, bank_data: str, regulatory_text: str) -> Dict:
    """Mock LLM response - replace with actual LLM API call"""
    # This would be replaced with actual LLM API call
    mock_response = {
        "ordinary_shares": {"value": 1000, "rule": "CRR Article 28 - Common shares issued"},
        "retained_earnings": {"value": 500, "rule": "CRR Article 26 - Retained earnings"},
        "cet1_total": {"value": 1500, "rule": "CRR Article 25 - CET1 calculation"}
    }
    return mock_response

def validate_corep_data(data: Dict) -> List[str]:
    """Basic validation for COREP C 01.00 data"""
    errors = []
    
    # Check for missing values
    for field, info in data.items():
        if info["value"] is None or info["value"] == "":
            errors.append(f"Missing value for {field}")
    
    # Check CET1 calculation
    if "ordinary_shares" in data and "retained_earnings" in data and "cet1_total" in data:
        calculated_cet1 = data["ordinary_shares"]["value"] + data["retained_earnings"]["value"]
        if calculated_cet1 != data["cet1_total"]["value"]:
            errors.append(f"CET1 total mismatch: {calculated_cet1} vs {data['cet1_total']['value']}")
    
    return errors

def display_corep_table(data: Dict):
    """Display COREP form extract as table"""
    st.subheader("COREP C 01.00 - Own Funds Extract")
    
    table_data = []
    for field, info in data.items():
        table_data.append({
            "Field": field.replace("_", " ").title(),
            "Value": f"€{info['value']:,}" if info['value'] else "N/A",
            "Regulatory Reference": info['rule']
        })
    
    df = pd.DataFrame(table_data)
    st.table(df)

# Load regulatory text
@st.cache_data
def load_regulatory_text():
    try:
        with open("regulatory_text.txt", "r") as f:
            return f.read()
    except FileNotFoundError:
        return "Regulatory text file not found. Please create regulatory_text.txt"

def main():
    st.title("PRA COREP Reporting Assistant - Prototype")
    st.write("Focus: COREP C 01.00 (Own Funds) - Key Fields Only")
    
    # User inputs
    st.header("Input Section")
    
    question = st.text_area(
        "Natural Language Question:",
        placeholder="e.g., Calculate CET1 capital for a bank with €1M ordinary shares and €500K retained earnings"
    )
    
    bank_data = st.text_area(
        "Bank Data:",
        placeholder="Enter relevant bank financial data..."
    )
    
    if st.button("Generate COREP Report"):
        if question and bank_data:
            # Load regulatory text
            regulatory_text = load_regulatory_text()
            
            # Query LLM (mock implementation)
            with st.spinner("Processing with LLM..."):
                corep_data = query_llm(question, bank_data, regulatory_text)
            
            # Validate data
            errors = validate_corep_data(corep_data)
            
            if errors:
                st.error("Validation Errors:")
                for error in errors:
                    st.write(f"• {error}")
            
            # Display results
            display_corep_table(corep_data)
            
            # Show audit trail
            st.subheader("Audit Trail")
            for field, info in corep_data.items():
                st.write(f"**{field.replace('_', ' ').title()}**: {info['rule']}")
        else:
            st.warning("Please provide both question and bank data")

if __name__ == "__main__":
    main()