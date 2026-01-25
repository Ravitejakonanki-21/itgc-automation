import pandas as pd
import os

def load_all():
    # Get the project root directory (parent of scripts/)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    
    users = pd.read_csv(os.path.join(project_root, "data", "user_access.csv"))
    approvals = pd.read_csv(os.path.join(project_root, "data", "approvals.csv"))
    logs = pd.read_csv(os.path.join(project_root, "data", "system_logs.csv"))
    return users, approvals, logs

