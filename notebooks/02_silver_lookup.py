# Databricks notebook source
from pyspark.sql import functions as F

dbutils.widgets.text("storage_account", "")
account = dbutils.widgets.get("storage_account")
assert account, "Set storage_account"
def lake(container, path):
    return f"abfss://{container}@{account}.dfs.core.windows.net/{path}"

dbutils.widgets.text("sourcefolder", "netflix_directors")
dbutils.widgets.text("targetfolder", "netflix_directors")
source = dbutils.widgets.get("sourcefolder")
target = dbutils.widgets.get("targetfolder")
df = spark.read.option("header", True).option("inferSchema", True).csv(lake("bronze", source))
# Full lookup snapshot; overwrite avoids duplicate rows on rerun.
df.write.format("delta").mode("overwrite").save(lake("silver", f"delta/{target}"))
