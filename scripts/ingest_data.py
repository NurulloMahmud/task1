import logging
from pathlib import Path
from dotenv import load_dotenv
import re, json, os
import psycopg2
from psycopg2 import Error

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def run_ingestion():
    load_dotenv()
    
    connection = cursor = None

    try:
        # validate environment variables
        required_vars = ["DB_HOST", "DB_USER", "DB_PASSWORD", "DB_NAME"]
        if not all(os.getenv(var) for var in required_vars):
            raise ValueError("Missing required environment variables")
        
        connection = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            dbname=os.getenv("DB_NAME"),
            connect_timeout=5
        )
        
        BASE_DIR = Path(__file__).resolve().parent.parent
        input_path = BASE_DIR / "data" / "task1_d.json"
        
        with open(input_path, "r", encoding="utf-8") as f:
            raw_data = f.read()
        
        # find `:name =>` and replace it with `"name":`
        data = re.sub(r':(\w+)\s*=>', r'"\1":', raw_data)
        python_data = json.loads(data)
        
        logger.info(f"Number of data entries: {len(python_data)}")
        
        cursor = connection.cursor()
        sql_query = """
            INSERT INTO raw_data (id, title, author, genre, publisher, year, price) 
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        
        values = [
            (item["id"], 
             item["title"], 
             item["author"], 
             item["genre"], 
             item["publisher"], 
             item["year"], 
             item["price"])
            for item in python_data
        ]
        
        cursor.executemany(sql_query, values)
        connection.commit()
        logger.info(f"{cursor.rowcount} records inserted successfully.")
        
    except FileNotFoundError as e:
        logger.error(f"File not found: {e}")
    except json.JSONDecodeError as e:
        logger.error(f"Invalid JSON format: {e}")
    except KeyError as e:
        logger.error(f"Key not found: {e}")
    except psycopg2.OperationalError as e:
        logger.error(f"Database connection error: {e}")
    except Error as e:
        logger.error(f"Unexpected database error: {e}")
        if connection:
            connection.rollback()
    except Exception as e:
        logger.error(f"Unexpected error {e}")
        if connection:
            connection.rollback()
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()

if __name__ == "__main__":
    run_ingestion()
