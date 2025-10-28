# Databricks notebook source
# DBTITLE 1,different joining methods
#inner 
# syntax
# DF1.join(DF2,DF1.key=DF2.key,join_type) 
# Full Outer Join --> Outer,Full,fullouter,full_outer
# left Outer Join --> Left,fullouter,left_outer
# Right Outer Join --> right,rightouter,right_outer
# Left Semi--> semi,leftsemi,left_semi
# Left Anti --> anti,leftanti,left_anti


# COMMAND ----------

# DBTITLE 1,Create Employee Dataframe
employee_data=[(10,"raju","1999","100","M",2000),(20,"ravi","1999","100","M",1000),(30,"avishu","2005","100","F",2500),(40,"rakesh kumar","1999","101","M",4000),(50,"ravi","2000","104","M",5000),(80,"sunny","2008","104","M",None)] # Create sample employee data as a list of tuples, where each tuple represents an employee record:
# (employee_id, name, doj (date of joining), employee_dep_id, gender, salary)

employee_schema=["employee_id","name","doj","employee_dep_id","gender","salary"] # Define the schema/column names for the employee DataFrame.


employee_df =spark.createDataFrame(data=employee_data,schema=employee_schema) # Create a Spark DataFrame using the sample data and schema.
display(employee_df) # Display the employee DataFrame in an interactive tabular view in Databricks.

# COMMAND ----------

department_data = [("hr","100"),("supply","200"),("sales","104"),("stock","400")] # Create sample department data as a list of tuples, where each tuple represents a department record:
# (dept_name, dept_id)
department_data_schema = ["dept_name","dept_id"] # Define the schema/column names for the department DataFrame.


departmentDf = spark.createDataFrame(data=department_data,schema = department_data_schema) # Create a Spark DataFrame using the sample department data and schema.
display(departmentDf) # Display the department DataFrame in an interactive tabular view in Databricks.

# COMMAND ----------

# DBTITLE 1,Inner join
df_join = employee_df.join(departmentDf,employee_df.employee_dep_id == departmentDf.dept_id , "inner" ) # Perform an inner join between employee_df and departmentDf DataFrames.
# - Join condition: employee_df.employee_dep_id matches departmentDf.dept_id
# - Inner join: only rows with matching department IDs in both DataFrames are included
# Store the result in df_join and display it in an interactive tabular view in Databricks.
display(df_join)

# COMMAND ----------

# DBTITLE 1,Full outer join
df_join = employee_df.join(departmentDf,employee_df.employee_dep_id == departmentDf.dept_id , "full" )
display(df_join) # Perform a full outer join between employee_df and departmentDf DataFrames.
# - Join condition: employee_df.employee_dep_id matches departmentDf.dept_id
# - Full outer join: includes all rows from both DataFrames, with nulls where there is no match
# Store the result in df_join and display it in an interactive tabular view in Databricks.

# COMMAND ----------

# DBTITLE 1,left outer join
df_join = employee_df.join(departmentDf,employee_df.employee_dep_id == departmentDf.dept_id , "left" )
display(df_join) # Perform a left outer join between employee_df and departmentDf DataFrames.
# - Join condition: employee_df.employee_dep_id matches departmentDf.dept_id
# - Left join: includes all rows from employee_df and matching rows from departmentDf; 
#   if there is no match, departmentDf columns will contain null
# Store the result in df_join and display it in an interactive tabular view in Databricks.

# COMMAND ----------

# DBTITLE 1,Right outer join
df_join = employee_df.join(departmentDf,employee_df.employee_dep_id == departmentDf.dept_id , "right" )
display(df_join) # Perform a right outer join between employee_df and departmentDf DataFrames.
# - Join condition: employee_df.employee_dep_id matches departmentDf.dept_id
# - Right join: includes all rows from departmentDf and matching rows from employee_df;
#   if there is no match, employee_df columns will contain null
# Store the result in df_join and display it in an interactive tabular view in Databricks.

# COMMAND ----------

display(employee_df) # Display the employee_df DataFrame in an interactive, tabular view in Databricks
display(departmentDf) # Display the departmentDf DataFrame in an interactive, tabular view in Databricks.

# COMMAND ----------

# DBTITLE 1,left semi join
df_join = employee_df.join(departmentDf,employee_df.employee_dep_id == departmentDf.dept_id , "semi" )
display(df_join) # Perform a left semi join between employee_df and departmentDf DataFrames.
# - Join condition: employee_df.employee_dep_id matches departmentDf.dept_id
# - Left semi join: returns only rows from employee_df that have a matching row in departmentDf;
#   unlike inner join, columns from departmentDf are not included
# Store the result in df_join and display it in an interactive tabular view in Databricks.

# COMMAND ----------

df_join = departmentDf.join(employee_df,employee_df.employee_dep_id == departmentDf.dept_id , "semi" )
display(df_join) # Perform a left semi join between departmentDf and employee_df DataFrames.
# - Join condition: employee_df.employee_dep_id matches departmentDf.dept_id
# - Left semi join: returns only rows from departmentDf that have a matching row in employee_df;
#   columns from employee_df are not included
# Store the result in df_join and display it in an interactive tabular view in Databricks.

# COMMAND ----------

# DBTITLE 1,Left anti join
df_join = employee_df.join(departmentDf,employee_df.employee_dep_id == departmentDf.dept_id , "left_anti" )
display(df_join) # Perform a left anti join between employee_df and departmentDf DataFrames.
# - Join condition: employee_df.employee_dep_id matches departmentDf.dept_id
# - Left anti join: returns only rows from employee_df that **do NOT** have a matching row in departmentDf
# Store the result in df_join and display it in an interactive tabular view in Databricks.

# COMMAND ----------

