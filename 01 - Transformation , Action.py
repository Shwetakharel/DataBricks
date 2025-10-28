# Databricks notebook source
# DBTITLE 1,Source file
dbutils.fs.ls("/FileStore/tables/")

# COMMAND ----------

# DBTITLE 1,Read the source data to create data frame
df = spark.read.format("csv").option("inferSchema",True).option("header",'true').option("sep",",").load("/Volumes/workspace/default/dataengineering/imdb_top_1000.csv")
display(df)

# COMMAND ----------

df.show()

# COMMAND ----------

df1 = df.filter(df.IMDB_Rating == 9.0)


# COMMAND ----------

df1.show()

# COMMAND ----------

# DBTITLE 1,Perform Narrow Transformation 1 : Filter
df1=df.filter(df.Genre=='Drama')


# COMMAND ----------

df1.show()

# COMMAND ----------

# DBTITLE 1,Perform Narrow Transformation 2 : Filter
df2=df.filter(df.Genre=="Action")


# COMMAND ----------

df2.show()

# COMMAND ----------



# COMMAND ----------

# DBTITLE 1,Perform Narrow Transformation 3 : Union
df3=df1.union(df2)

# COMMAND ----------

display(df3)

# COMMAND ----------

# DBTITLE 1,Perform Wide Transformation  : GroupBy
df4=df3.groupBy("Released_Year").count()


# COMMAND ----------

df4.head(10)

# COMMAND ----------

# DBTITLE 1,Calling Action
df4.collect()

# COMMAND ----------

display(df4)

# COMMAND ----------

df.show()

# COMMAND ----------

