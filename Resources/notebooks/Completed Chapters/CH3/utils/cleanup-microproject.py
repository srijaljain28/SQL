# Databricks notebook source
class Cleanup():
    def __init__(self):
        self.db_name = "club_db"
        self.db_location = f"/user/hive/warehouse/{self.db_name}.db"
  
    def clean(self):
        if spark.sql(f"SHOW DATABASES").filter(f"databaseName == '{self.db_name}'").count() == 1:
            print(f"Dropping the database {self.db_name}...", end='')
            spark.sql(f"DROP DATABASE {self.db_name} CASCADE")
            print("Done")
    
        print(f"Deleting {self.db_location}...", end='')
        dbutils.fs.rm(self.db_location, True)
        print("Done")
  

CL = Cleanup()
CL.clean()
