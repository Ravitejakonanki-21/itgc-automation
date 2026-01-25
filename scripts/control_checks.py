import pandas as pd
from datetime import datetime, timedelta

# Control 1 — Missing Access Approval
def check_missing_approvals(users, approvals):
    merged = users.merge(approvals, on="user_id", how="left")
    findings = merged[merged["approved_by"].isna()]

    findings = findings.assign(
        control_name="Missing Access Approval",
        severity="High",
        finding_date=datetime.today().date(),
        status="Open"
    )

    return findings[["control_name","user_id","system","severity","finding_date","status"]]


# Control 2 — Inactive Admin Accounts
def check_inactive_admins(users):
    users["last_login"] = pd.to_datetime(users["last_login"])
    threshold = datetime.today() - timedelta(days=90)

    inactive = users[
        (users["role"]=="Admin") &
        (users["last_login"] < threshold)
    ]

    inactive = inactive.assign(
        control_name="Inactive Admin Account",
        severity="Medium",
        finding_date=datetime.today().date(),
        status="Open"
    )

    return inactive[["control_name","user_id","system","severity","finding_date","status"]]


# Control 3 — Access Conflict Example
def check_access_conflicts(users):
    conflict_users = users[users["role"]=="Admin"]

    conflict_users = conflict_users.assign(
        control_name="Excessive Privilege Conflict",
        severity="High",
        finding_date=datetime.today().date(),
        status="Open"
    )

    return conflict_users[["control_name","user_id","system","severity","finding_date","status"]]

