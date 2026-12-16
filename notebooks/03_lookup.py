# Databricks notebook source
files = [{"sourcefolder": n, "targetfolder": n} for n in
         ["netflix_directors", "netflix_cast", "netflix_countries", "netflix_category"]]
dbutils.jobs.taskValues.set(key="my_arr", value=files)
