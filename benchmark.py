# Compara pandas (1 maquina, memoria) x PySpark em agregacoes
import sys, time, json, shutil, os
import pandas as pd
from pyspark.sql import SparkSession, functions as F

csv = sys.argv[1]
base = os.path.splitext(csv)[0]
spark = (SparkSession.builder.master("local[*]").appName("bd2")
         .config("spark.driver.memory", "2g").config("spark.ui.enabled", "false")
         .config("spark.sql.shuffle.partitions", "8").getOrCreate())
spark.sparkContext.setLogLevel("ERROR")
res = {}

def cronometrar(nome, f):
    t = time.perf_counter(); out = f(); res[nome] = round(time.perf_counter() - t, 2); return out

def p():
    df = pd.read_csv(csv)
    df["total"] = df["quantidade"] * df["valor"]
    return df.groupby(["categoria","uf"])["total"].agg(["sum","mean","count"]).reset_index()
r_pd = cronometrar("pandas_csv", p)

def agrega(df):
    df = df.withColumn("total", F.col("quantidade") * F.col("valor"))
    return df.groupBy("categoria","uf").agg(F.sum("total").alias("sum"),
            F.avg("total").alias("mean"), F.count("*").alias("count")).collect()

cronometrar("spark_csv", lambda: agrega(spark.read.csv(csv, header=True, inferSchema=True)))

def conv():
    shutil.rmtree(base + "_parquet", ignore_errors=True)
    spark.read.csv(csv, header=True, inferSchema=True).write.parquet(base + "_parquet")
cronometrar("conversao_parquet", conv)
cronometrar("spark_parquet", lambda: agrega(spark.read.parquet(base + "_parquet")))

def mr():
    rdd = spark.sparkContext.textFile(csv)
    cab = rdd.first()
    return (rdd.filter(lambda l: l != cab)
               .map(lambda l: l.split(","))
               .map(lambda c: (c[2], int(c[5]) * float(c[6])))
               .reduceByKey(lambda a, b: a + b).collect())
r_mr = cronometrar("spark_rdd_mapreduce", mr)

tot_pd = r_pd.groupby("categoria")["sum"].sum().round(2).to_dict()
tot_mr = {k: round(v, 2) for k, v in r_mr}
res["resultados_conferem"] = all(abs(tot_pd[k] - tot_mr[k]) < 1 for k in tot_pd)
res["tamanho_csv_MB"] = round(os.path.getsize(csv) / 1e6, 1)
res["tamanho_parquet_MB"] = round(sum(os.path.getsize(os.path.join(base + "_parquet", f))
                                      for f in os.listdir(base + "_parquet")) / 1e6, 1)
print(json.dumps(res))
spark.stop()
