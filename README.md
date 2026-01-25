# ITGC Audit Automation & Risk Compliance Monitoring System

## 🎯 Project Overview

This integrated system combines two projects:

### Project 1: ITGC Audit Automation System
- Automatically reviews audit evidence
- Detects missing approvals, access conflicts, inactive admins
- Reduces manual audit effort

### Project 2: Risk & Compliance Monitoring Dashboard
- Stores audit findings in database
- Calculates risk scores
- Visualizes compliance and incident trends in Power BI

## ⚙️ Tech Stack

| Layer | Tools |
|-------|-------|
| Data Processing | Python (Pandas) |
| Automation | Python Scripts |
| Database | SQLite / PostgreSQL |
| Visualization | Power BI |
| Scheduler | Task Scheduler / Cron |
| Version Control | GitHub |

## 📁 Folder Structure

```
ITGC_Risk_Compliance_Project/
│
├── data/
│   ├── user_access.csv
│   ├── approvals.csv
│   └── system_logs.csv
│
├── database/
│   └── db_config.py
│
├── scripts/
│   ├── load_data.py
│   ├── control_checks.py
│   └── generate_findings.py
│
├── outputs/
│   └── audit_findings.csv
│
├── powerbi/
│   └── Risk_Compliance_Dashboard.pbix   (to be created)
│
├── requirements.txt
└── README.md
```

## 🚀 Installation & Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run Audit Automation

```bash
python scripts/generate_findings.py
```

## 📊 Output

After running the automation script, you will get:

- **Database**: `audit.db` (SQLite database with audit findings)
- **CSV File**: `outputs/audit_findings.csv` (for Power BI import)

## 🔍 ITGC Controls Implemented

1. **Missing Access Approval** - Detects users without proper approval records
2. **Inactive Admin Accounts** - Identifies admin accounts inactive for 90+ days
3. **Excessive Privilege Conflict** - Flags admin role assignments

## 📈 Next Steps

1. Import `outputs/audit_findings.csv` into Power BI
2. Create visualizations for:
   - Compliance trends over time
   - Risk score calculations
   - Incident trends by severity
   - System-wise findings distribution

## 🔧 Configuration

Database configuration can be modified in `database/db_config.py`:
- Default: SQLite (`sqlite:///audit.db`)
- For PostgreSQL: `postgresql://user:password@localhost/dbname`

