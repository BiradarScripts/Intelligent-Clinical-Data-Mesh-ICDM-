import pandas as pd
import numpy as np

def calculate_dqi(df):
    """
    Calculates the Data Quality Index (DQI) based on the formula:
    DQI = 0.35S + 0.25I + 0.20C + 0.10T + 0.10K 
    """
    # Normalize scores (Mock logic: In a real app, these are derived from raw volume/limits)
    # Ensuring scores are between 0 and 100 [cite: 43]
    df['Safety_Score'] = df['safety_issues'].apply(lambda x: max(0, 100 - (x * 10)))
    df['Integrity_Score'] = df['deviations'].apply(lambda x: max(0, 100 - (x * 5)))
    df['Completeness_Score'] = df['missing_pages'].apply(lambda x: max(0, 100 - (x * 5)))
    df['Timeliness_Score'] = df['query_delay_days'].apply(lambda x: max(0, 100 - (x * 2)))
    df['Consistency_Score'] = df['lab_discrepancies'].apply(lambda x: max(0, 100 - (x * 10)))

    # Apply Weights [cite: 37]
    df['DQI_Score'] = (
        (0.35 * df['Safety_Score']) +
        (0.25 * df['Integrity_Score']) +
        (0.20 * df['Completeness_Score']) +
        (0.10 * df['Timeliness_Score']) +
        (0.10 * df['Consistency_Score'])
    )
    return df

def determine_risk_category(score):
    """
    Maps DQI Score to Risk Action [cite: 45]
    """
    if score >= 90:
        return "Excellent (Maintain)"
    elif score >= 70:
        return "At Risk (Remote Review)"
    else:
        return "Critical (Immediate Escalation)"

def check_clean_patient(row):
    """
    Determines Clean Patient Status (Binary Flag).
    Must meet ALL 5 conditions [cite: 47-52].
    """
    conditions = [
        row['missing_pages'] == 0,      # No missing visits/pages
        row['open_queries'] == 0,       # No open queries
        row['crfs_verified'] == True,   # All CRFs verified
        row['safety_issues'] == 0,      # No safety discrepancies
        row['lab_discrepancies'] == 0   # No unresolved reconciliation
    ]
    
    # Returns 1 if all true, else 0 [cite: 56]
    return 1 if all(conditions) else 0