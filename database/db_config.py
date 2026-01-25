from sqlalchemy import create_engine
import os

# Get the project root directory (parent of database/)
db_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(db_dir)
db_path = os.path.join(project_root, "audit.db")

engine = create_engine(f"sqlite:///{db_path}")

