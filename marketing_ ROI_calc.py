# GROWTH ENGINEERING: CAC vs LTV CALCULATOR
# System: Automated Efficiency Analysis

def calculate_viability(cac, ltv, churn_rate):
    """
    Determines if a channel is scalable based on 3:1 LTV:CAC ratio.
    """
    ratio = ltv / cac
    
    if ratio > 3.0 and churn_rate < 0.05:
        return "SCALE_AGGRESSIVELY"
    elif ratio > 3.0 and churn_rate >= 0.05:
        return "FIX_RETENTION_FIRST"
    else:
        return "KILL_CHANNEL"

# TODO: Connect to HubSpot API for real-time feed