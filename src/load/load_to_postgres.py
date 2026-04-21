from datetime import datetime
from src.extract.fetch_crypto import fetch_crypto_data
from src.utils.db_connection import get_connection
from src.utils.logger import get_logger


logger = get_logger()


def load_to_postgres(data):
     conn = None
     cursor = None

     try:
        conn = get_connection()
        cursor = conn.cursor()

        for coin, value in data.items():
            price = value["usd"]
            cursor.execute(
                """
                INSERT INTO crypto_prices 
                (symbol, price_usd)
                VALUES (%s, %s)
                """,
                (coin, price)
            )

        conn.commit()
        logger.info("Data loaded successfully")

     except Exception as e:
        logger.error(f"Error loading data: {e}")

     finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

        

if __name__ == "__main__":
    data = fetch_crypto_data()
    load_to_postgres(data)