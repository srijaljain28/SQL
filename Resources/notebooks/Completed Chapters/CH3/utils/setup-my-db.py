# Databricks notebook source
class Setup():
    def __init__(self):
        self.db_name = "my_db"
        self.db_location = f"/user/hive/warehouse/{self.db_name}.db"

    def delete_db(self):
        if spark.sql(f"SHOW DATABASES").filter(f"databaseName == '{self.db_name}'").count() == 1:
            print(f"Dropping the database {self.db_name}...", end='')
            spark.sql(f"DROP DATABASE {self.db_name} CASCADE")
            print("Done")
    
        db_location = f"/user/hive/warehouse/{self.db_name}.db"
        print(f"{db_location}...", end='')
        dbutils.fs.rm(db_location, True)
        print("Done")
    
    def setup_table(self, spark):
        spark.sql(f"""CREATE DATABASE IF NOT EXISTS {self.db_name}""")
        spark.sql(f"""CREATE OR REPLACE TABLE {self.db_name}.diamonds(
                        carat DOUBLE,
                        clarity STRING,
                        color STRING,
                        cut STRING,
                        depth STRING,
                        price DOUBLE)""")
        spark.sql(f"""INSERT INTO {self.db_name}.diamonds 
                      SELECT * FROM json.`/FileStore/sql-data/diamonds.json`""")
        

DB = Setup()
DB.delete_db()
