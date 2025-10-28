# Databricks notebook source
# DBTITLE 1,Create Dataframe
employee_data=[(10,"raju","1999","100","M",2000),(20,"ravi","1999","100","M",1000),(30,"avishu","2005","100","F",2500),(40,"rakesh kumar","1999","101","M",4000),(50,"ravi","2000","104","M",5000),(80,"sunny","2008","104","M",None)]

employee_schema=["employee_id","name","doj","employee_dep_id","gender","salary"]


employee_df =spark.createDataFrame(data=employee_data,schema=employee_schema)
display(employee_df)

# COMMAND ----------

employee_df.printSchema()

# COMMAND ----------

# DBTITLE 1,==,>,<,<=,>=<,!=
display(employee_df.filter(employee_df.gender == 'F'))  # ==,>,<,<=,>=<,!=

# COMMAND ----------

display(employee_df.filter((employee_df.salary >= 9000) | (employee_df.doj=="2000")))   #& ,|

# COMMAND ----------

display(employee_df.filter((employee_df.salary<=5000) | (employee_df.doj=="2000")))   #& ,|

# COMMAND ----------

 v = "hello"

# COMMAND ----------

display(employee_df.filter(employee_df.name.startswith("r")))

# COMMAND ----------

display(employee_df.filter(employee_df.name.endswith("i")))

# COMMAND ----------

display(employee_df.filter(employee_df.name.contains("vi"))) 

# COMMAND ----------

display(employee_df.filter(employee_df.salary.isNull())) #isNull,isNotNull 

# COMMAND ----------

display(employee_df.filter(employee_df.salary.isin(1000,5000,2500))) #isin

# COMMAND ----------

display(employee_df.filter(employee_df.name.like('%u')))

# COMMAND ----------

# DBTITLE 1,syntax
# df.withColumn("new_col",value)
# df.withColumnRenamed("old_col","old_col")
# df.drop("col_name",value)

# COMMAND ----------

employee_data=[[10,"raju","1999","100","M",2000],[20,"raju","1999","100","M",2000],[30,"avishu","2005","100","F",2500],[40,"rakesh","1999","101","M",4000],[50,"ravi","2000","107","M",5000],[60,"rashmi","2000","106","F",9000],[70,"rahul kumar","2000","107","M",5670],[80,"rami","2000","109","F",5600]]

employee_schema=["employee_id","name","doj","employee_dep_id","gender","salary"]


employee_df =spark.createDataFrame(data=employee_data,schema=employee_schema)
display(employee_df)

# COMMAND ----------

# DBTITLE 1,ADD NEW COLUM USING CONSTANT LITERAL
from pyspark.sql.functions import lit
empdf_addcol=employee_df.withColumn("LOCATION",lit("mumbai")).show()

# COMMAND ----------

# DBTITLE 1,ADD NEW COLUMN USING CALCULATION
# Sample data
data = [("John", "Doe", 50000),
        ("Jane", "Smith", 60000),
        ("Bob", "Johnson", 75000)]

# Define the schema
schema = ["firstname", "lastname", "salary"]

# Create a DataFrame
empdf = spark.createDataFrame(data, schema=schema)

# Add columns
empdf_addcolumn = empdf.withColumn("bonus", empdf.salary * 0.3).withColumn("Name", concat("firstname", lit(" "), "lastname"))

# Display the DataFrame
empdf_addcolumn.show()

# COMMAND ----------

from pyspark.sql.functions import *

# COMMAND ----------

# DBTITLE 1,Rename a column
