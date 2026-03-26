#!/usr/bin/env python3
"""
流失预警模型训练脚本
"""
import pymysql
from datetime import timedelta
from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder.appName("LossPrediction").enableHiveSupport().getOrCreate()

user_action_df = spark.sql("SELECT * FROM dwd_user_video_action")
user_action_df = user_action_df.withColumn("action_date", to_date(from_unixtime(col("ts"))))
max_date = user_action_df.agg({"action_date": "max"}).collect()[0][0]

# 过去7天特征
seven_days_ago = max_date - timedelta(days=7)
feature_df = user_action_df.filter(col("action_date") >= seven_days_ago) \
    .groupBy("user_id") \
    .agg(
        sum(when(col("action") == "play", col("duration")).otherwise(0)).alias("total_watch_duration_7d"),
        sum(when(col("action").isin(["like","comment","share"]), 1).otherwise(0)).alias("total_interactions_7d"),
        sum(when(col("action") == "follow", 1).otherwise(0)).alias("total_follows_7d"),
        countDistinct("action_date").alias("active_days_7d")
    )

# 未来7天标签
seven_days_later = max_date + timedelta(days=7)
future_actions = user_action_df.filter(col("action_date") > max_date) \
    .filter(col("action_date") <= seven_days_later) \
    .groupBy("user_id") \
    .agg(count("*").alias("future_actions"))

train_df = feature_df.join(future_actions, "user_id", "left").fillna(0, subset=["future_actions"])
train_df = train_df.withColumn("label", when(col("future_actions") > 0, 1.0).otherwise(0.0))

from pyspark.ml.feature import VectorAssembler
from pyspark.ml.classification import LogisticRegression
from pyspark.ml.evaluation import BinaryClassificationEvaluator

feature_cols = ["total_watch_duration_7d", "total_interactions_7d", "total_follows_7d", "active_days_7d"]
assembler = VectorAssembler(inputCols=feature_cols, outputCol="features")
train_data = assembler.transform(train_df).select("features", "label")

train, test = train_data.randomSplit([0.8, 0.2], seed=42)
lr = LogisticRegression(featuresCol="features", labelCol="label", maxIter=10)
model = lr.fit(train)

pred = model.transform(test)
evaluator = BinaryClassificationEvaluator()
auc = evaluator.evaluate(pred)
print(f"AUC: {auc}")

all_features = assembler.transform(feature_df).select("user_id", "features")
all_preds = model.transform(all_features).select("user_id", "probability", "prediction")
all_preds = all_preds.withColumn("loss_prob", col("probability").getItem(1))

pdf = all_preds.select("user_id", "loss_prob", "prediction").toPandas()

conn = pymysql.connect(host='localhost', user='root', password='344276714', database='analytics')
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS user_loss_prediction (
        user_id VARCHAR(50) PRIMARY KEY,
        loss_prob FLOAT,
        prediction INT,
        update_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
    )
""")
cursor.execute("TRUNCATE TABLE user_loss_prediction")
for _, row in pdf.iterrows():
    cursor.execute("INSERT INTO user_loss_prediction (user_id, loss_prob, prediction) VALUES (%s, %s, %s)",
                   (row['user_id'], row['loss_prob'], row['prediction']))
conn.commit()
cursor.close()
conn.close()

print("流失预测模型完成")
spark.stop()
