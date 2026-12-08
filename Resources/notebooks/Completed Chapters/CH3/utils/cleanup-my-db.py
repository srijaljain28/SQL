# Databricks notebook source
class Cleanup():
    def delete_db(self, db_name):
        if spark.sql(f"SHOW DATABASES").filter(f"databaseName == '{db_name}'").count() == 1:
            print(f"Dropping the database {db_name}...", end='')
            spark.sql(f"DROP DATABASE {db_name} CASCADE")
            print("Done")
    
        db_location = f"/user/hive/warehouse/{db_name}.db"
        print(f"{db_location}...", end='')
        dbutils.fs.rm(db_location, True)
        print("Done")

class SetupDeltaFeatures():
    def enableRename(self, spark):
        spark.conf.set("spark.databricks.delta.alterTable.rename.enabledOnAWS", "true")

    def enableDrop(self, spark):        
        spark.sql(f"""ALTER TABLE my_db.facility SET TBLPROPERTIES (
                        'delta.columnMapping.mode' = 'name',
                        'delta.minReaderVersion' = '2',
                        'delta.minWriterVersion' = '5')""")
        
        spark.sql("""ALTER TABLE my_db.facility SET TBLPROPERTIES ('delta.columnMapping.mode' = 'name')""")

CL = Cleanup()
CL.delete_db("test_db")
CL.delete_db("my_db")

DB = SetupDeltaFeatures()
