import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
load_dotenv()
def fetch_data():
    try:
        db_user = os.environ.get("DB_USER", "root")
        db_password = os.environ.get("DB_PASSWORD", "")
        db_host = os.environ.get("DB_HOST", "localhost")
        db_name = os.environ.get("DB_NAME", "career_vista")
        engine = create_engine(f"mysql+pymysql://{db_user}:{db_password}@{db_host}/{db_name}")
        query = "SELECT * FROM students"
        df = pd.read_sql(query, engine)
        return df
    except Exception as e:
        print("Database Error:", e)
        return None
if __name__ == "__main__":
    data = fetch_data()
    if data is not None:
        print("Student Records Fetched Successfully!")
        print(data.head(10))
        print("Total Records:", len(data))
