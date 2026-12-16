# Databricks notebook source
from pyspark.sql import functions as F

dbutils.widgets.text("storage_account", "")
account = dbutils.widgets.get("storage_account")
assert account, "Set storage_account"
def lake(container, path):
    return f"abfss://{container}@{account}.dfs.core.windows.net/{path}"

# One checkpoint per source; run as a finite incremental job.
query = (spark.readStream.format("cloudFiles")
    .option("cloudFiles.format", "csv")
    .option("header", "true")
    .option("cloudFiles.schemaLocation", lake("silver", "schema/netflix_titles"))
    .load(lake("raw", "netflix_titles"))
    .writeStream.format("delta")
    .option("checkpointLocation", lake("silver", "checkpoint/netflix_titles"))
    .trigger(availableNow=True)
    .start(lake("bronze", "netflix_titles")))
query.awaitTermination()
