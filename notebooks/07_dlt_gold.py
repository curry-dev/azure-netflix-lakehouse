# Databricks notebook source
import dlt
from pyspark.sql import functions as F
account = spark.conf.get("project.storage_account")
include_lookups = spark.conf.get("project.include_lookups", "false").lower() == "true"
def silver(path):
    return f"abfss://silver@{account}.dfs.core.windows.net/{path}"

# Silver is a full snapshot, so use batch reads / materialized views.
@dlt.table(name="gold_netflixtitles")
@dlt.expect_all_or_drop({"valid_show_id": "show_id IS NOT NULL", "valid_flag": "newflag IS NOT NULL"})
def gold_titles():
    return spark.read.format("delta").load(silver("netflix_titles")).withColumn("newflag", F.lit(1))

def register_lookup(name):
    @dlt.table(name="gold_" + name.replace("_", ""))
    @dlt.expect_or_drop("valid_show_id", "show_id IS NOT NULL")
    def lookup():
        return spark.read.format("delta").load(silver("delta/" + name))

if include_lookups:
    for name in ["netflix_directors", "netflix_cast", "netflix_countries", "netflix_category"]:
        register_lookup(name)
