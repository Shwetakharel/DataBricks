# Databricks notebook source
# DBTITLE 1,syntax
# df = spark.read.format(file_type)\
#     .option(csv,parquet,orc,json,avro)
#     .option("inferSchema")
#     .option("header",)
#     .option("sep",)
#     .schema(schema_df)
#     .load(file_location)
    

# COMMAND ----------

# DBTITLE 1,read the csv file
df = spark.read.format("csv").option("inferSchema",True).option("header",True).option("sep",",").load("/Volumes/workspace/default/dataengineering/city_sales.csv")
display(df)
print(df.count())

# COMMAND ----------

df = spark.read.format("csv").options(inferSchema=True,header=True,sep=",").load("/Volumes/workspace/default/dataengineering/city_sales.csv")
display(df)

# COMMAND ----------

df.printSchema()

# COMMAND ----------

# DBTITLE 1,Read Multiple files
# reading mutiple files
dataframe1=spark.read.format('csv').options(header="True",sep=",",inferSchema=True).load(["dbfs:/Volumes/workspace/default/dataengineering/city_sales.csv","dbfs:/Volumes/workspace/default/dataengineering/players.csv"])
display(dataframe1)

# COMMAND ----------

dataframe1.printSchema()

# COMMAND ----------

# DBTITLE 1, READ ALL CSV FILES UNDER A FOLDER
data=spark.read.format('csv').options(header="True",sep=",").load("dbfs:/FileStore/tables/")


# COMMAND ----------

# DBTITLE 1,CREATE YOUR OWN SCHEMA
#create own schema
from pyspark.sql.types import *


schema_defined=StructType([StructField('Date',DateType(),True),
                           StructField('Num',IntegerType(),True),
                           StructField('City',StringType(),True)])

# COMMAND ----------

schema = StructType([StructField('Series_Title',StringType(),True),
                    StructField('Released_Year',IntegerType(),True),
                    StructField('Runtime',IntegerType(),True),
                    StructField('Genre',StringType(),True),
                    StructField('IMDB_Rating',StringType(),True),
                    StructField('Director',StringType(),True),
                    StructField('Star1',StringType(),True),
                    StructField('No_of_Votes',IntegerType(),True),
                    StructField('Gross',StringType(),True),
                    StructField('Metascore',StringType(),True)])

# COMMAND ----------

print(schema_defined)

# COMMAND ----------

df.show()

# COMMAND ----------

movie_schema = StructType([
    StructField('Name', StringType(), True),
    StructField('Released_Year', IntegerType(), True),
    StructField('Runtime', IntegerType(), True),
    StructField('Genre', StringType(), True),
    StructField('IMDB_Rating', DoubleType(), True),
    StructField('Director', StringType(), True),
    StructField('Star1', StringType(), True),
    StructField('No_of_Votes', IntegerType(), True),
    StructField('Gross', IntegerType(), True),
    StructField('Metascore', IntegerType(), True),
])

# COMMAND ----------

df = spark.read.format("csv").schema(movie_schema).option("header",True).option("sep",",").load("/FileStore/tables/imdb_top_1000.csv")

# COMMAND ----------

df.printSchema()

# COMMAND ----------

movie_schema="Name STRING, Released_Year INT, Runtime INT, Genre STRING, IMDB_Rating DOUBLE, Director STRING, Star1 STRING, No_of_Votes INT, Gross INT, Metascore INT"


# COMMAND ----------

df.printSchema()

# COMMAND ----------

