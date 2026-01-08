import pandas as pd
import numpy as np
import random

def generate_mock_data(num_sites=20, num_patients=200):
    # Generate Site Data
    sites = [f"Site-{i:03d}" for i in range(1, num_sites + 1)]
    
    data = []
    for site in sites:
        # Randomized metrics to simulate "Bronze" raw data [cite: 28]
        entry = {
            'Site_ID': site,
            'safety_issues': np.random.randint(0, 5),    # Used for Safety Score (35%)
            'deviations': np.random.randint(0, 8),       # Used for Integrity Score (25%)
            'missing_pages': np.random.randint(0, 10),   # Used for Completeness (20%)
            'query_delay_days': np.random.randint(0, 20),# Used for Timeliness (10%)
            'lab_discrepancies': np.random.randint(0, 5) # Used for Consistency (10%)
        }
        data.append(entry)
        
    site_df = pd.DataFrame(data)

    # Generate Patient Data for Drill-Down
    patients = []
    for _ in range(num_patients):
        patients.append({
            'Patient_ID': f"PT-{np.random.randint(1000, 9999)}",
            'Site_ID': random.choice(sites),
            'missing_pages': np.random.choice([0, 1, 2], p=[0.8, 0.15, 0.05]),
            'open_queries': np.random.choice([0, 1, 5], p=[0.7, 0.2, 0.1]),
            'crfs_verified': np.random.choice([True, False], p=[0.85, 0.15]),
            'safety_issues': np.random.choice([0, 1], p=[0.95, 0.05]),
            'lab_discrepancies': np.random.choice([0, 1], p=[0.9, 0.1])
        })
    patient_df = pd.DataFrame(patients)
    
    return site_df, patient_df