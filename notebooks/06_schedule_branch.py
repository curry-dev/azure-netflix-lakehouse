# Databricks notebook source
print(dbutils.jobs.taskValues.get(taskKey="WeekdayLookup", key="weekoutput", debugValue=0))
