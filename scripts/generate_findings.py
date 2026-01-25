import sys
import os
import pandas as pd

# Add project root to path for imports
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)
sys.path.insert(0, project_root)

from scripts.load_data import load_all
from scripts.control_checks import check_missing_approvals, check_inactive_admins, check_access_conflicts
from database.db_config import engine

users, approvals, logs = load_all()

f1 = check_missing_approvals(users, approvals)
f2 = check_inactive_admins(users)
f3 = check_access_conflicts(users)

all_findings = pd.concat([f1, f2, f3])

# Save to database

all_findings.to_sql("audit_findings", engine, if_exists="replace", index=False)

# Also export CSV for Power BI
output_path = os.path.join(project_root, "outputs", "audit_findings.csv")
os.makedirs(os.path.dirname(output_path), exist_ok=True)
all_findings.to_csv(output_path, index=False)

print("Audit Findings Generated Successfully")
print(f"Database saved to: {os.path.join(project_root, 'audit.db')}")
print(f"CSV exported to: {output_path}")
print(f"\nTotal findings: {len(all_findings)}")
print(f"\nFindings by severity:\n{all_findings['severity'].value_counts()}")

