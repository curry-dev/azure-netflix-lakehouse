# Databricks notebook source
from datetime import datetime, timezone
# ISO weekday: Sunday = 7; optional override for testing.
dbutils.widgets.text("weekday", "")
value = dbutils.widgets.get("weekday")
weekday = int(value) if value else datetime.now(timezone.utc).isoweekday()
assert 1 <= weekday <= 7
dbutils.jobs.taskValues.set(key="weekoutput", value=weekday)
