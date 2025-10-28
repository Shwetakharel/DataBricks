# Databricks notebook source
# dbutils.fs.help()
# dbutils.notebook.help()
# dbutils.widgets.help()
# dbutils.secrets.help("get")
# dbutils.fs.help("cp")
# dbutils.notebook.help("exit")

# COMMAND ----------

# DBTITLE 1,dbutils.fs.help()
dbutils.fs.cp()

# COMMAND ----------

# DBTITLE 1,dbutils.notebook.help()
dbutils.notebook.help()

# COMMAND ----------

# DBTITLE 1,dbutils.widgets.help()
dbutils.widgets.help()

# COMMAND ----------

# DBTITLE 1,dbutils.secrets.help()
dbutils.secrets.help()

# COMMAND ----------

# DBTITLE 1,dbutils.fs.help("cp")
dbutils.fs.help("cp")

# COMMAND ----------

# DBTITLE 1,dbutils.notebook.help("exit")
dbutils.notebook.help("exit")

# COMMAND ----------

# DBTITLE 1,DBUtils File System Commandas
dbutils.fs.ls("/FileStore/tables")

# COMMAND ----------

dbutils.fs.head("/FileStore/tables")

# COMMAND ----------

dbutils.fs.head("/FileStore/tables/imdb_top_1000.csv")

# COMMAND ----------

# dbutils.fs.mkdirs("/FileStore/tutorial/test")
dbutils.fs.ls("/FileStore/")

# COMMAND ----------

dbutils.fs.cp("/FileStore/tutorial/imdb_top_1000.csv","/FileStore/tutorial/test")

# COMMAND ----------

dbutils.fs.cp("/FileStore/tables/batsman_runs_ipl.csv","/FileStore/images")

# COMMAND ----------

dbutils.fs.help("put")

# COMMAND ----------

dbutils.fs.put("/FileStore/tutorial/test/test.txt","hello")

# COMMAND ----------

dbutils.fs.head("/FileStore/tutorial/test/test.txt")

# COMMAND ----------

dbutils.fs.rm("/FileStore/images/batsman_runs_ipl.csv")

# COMMAND ----------

dbutils.fs.rm("/FileStore/t",True)

# COMMAND ----------

# DBTITLE 1,DBUtils Notebook comand
dnutils.notebook.run(" ",60)

# COMMAND ----------

# DBTITLE 1,Widgets

dbutils.widgets.text("folder_name", "hello")
# dbutils.widgets.remove("drop_doen")
# dbutils.widgets.removeAll()

# COMMAND ----------

# dbutils.widgets.text("folder_name", ",")

# COMMAND ----------

folder=dbutils.widgets.get("multiselect")
print(folder)

# COMMAND ----------

dbutils.widgets.dropdown("drop_down", "1",['1', '2', '3', '4', '5', '6', '7', '8', '9'])
dbutils.widgets.combobox("combo_box", "1",['1', '2', '3', '4', '5', '6', '7', '8', '9','10','21'])
dbutils.widgets.multiselect("multiselect","name",["name","hello","my","hi","bye"])
#  

# COMMAND ----------

[str(x) for x in range(1,10)]

# COMMAND ----------

(i for i in range(100))

# COMMAND ----------

l=[]
for i in range(100):
    l.append(i)
l

# COMMAND ----------

dbutils.widgets.get("multiselect")

# COMMAND ----------

dbutils.fs.help()

# COMMAND ----------

