"""Connect to Snowflake and print account metadata without exposing credentials."""

import os

import snowflake.connector


def main() -> None:
    connection = snowflake.connector.connect(
        account=os.environ["SNOWFLAKE_ACCOUNT"],
        user=os.environ["SNOWFLAKE_USER"],
        password=os.environ["SNOWFLAKE_PASSWORD"],
        warehouse=os.environ["SNOWFLAKE_WAREHOUSE"],
        database=os.environ["SNOWFLAKE_DATABASE"],
        schema=os.environ["SNOWFLAKE_SCHEMA"],
    )
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT CURRENT_VERSION(), CURRENT_DATABASE(), CURRENT_SCHEMA()"
            )
            version, database, schema = cursor.fetchone()
            print(f"Snowflake version: {version}")
            print(f"Current database: {database}")
            print(f"Current schema: {schema}")
    finally:
        connection.close()


if __name__ == "__main__":
    main()
