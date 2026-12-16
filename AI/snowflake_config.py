import os
import snowflake.connector
from dotenv import load_dotenv

load_dotenv()


# Function to create a Snowflake connection
def get_connection():
    return snowflake.connector.connect(
        user=os.getenv("SNOWFLAKE_USER", ""),
        password=os.getenv("SNOWFLAKE_PASSWORD", ""),
        account=os.getenv("SNOWFLAKE_ACCOUNT", ""),
        database=os.getenv("SNOWFLAKE_DATABASE", ""),
        schema=os.getenv("SNOWFLAKE_SCHEMA", "PUBLIC"),
    )
