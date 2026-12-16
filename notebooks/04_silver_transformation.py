# Databricks notebook source
from pyspark.sql import functions as F

dbutils.widgets.text("storage_account", "")
account = dbutils.widgets.get("storage_account")
assert account, "Set storage_account"
def lake(container, path):
    return f"abfss://{container}@{account}.dfs.core.windows.net/{path}"

from pyspark.sql.window import Window

df = spark.read.format("delta").load(lake("bronze", "netflix_titles"))
for name in ("duration_minutes", "duration_seasons"):
    df = df.withColumn(name, F.coalesce(F.expr(f"try_cast(`{name}` as int)"), F.lit(0)))
df = (df.withColumn("Shorttitle", F.split("title", ":").getItem(0))
        .withColumn("rating", F.split("rating", "-").getItem(0))
        .withColumn("type_flag", F.when(F.col("type") == "Movie", 1).when(F.col("type") == "TV Show", 2).otherwise(0))
        .withColumn("duration_ranking", F.dense_rank().over(Window.orderBy(F.col("duration_minutes").desc()))))
display(df.groupBy("type").count())
df.write.format("delta").mode("overwrite").save(lake("silver", "netflix_titles"))
