# 短视频内容消费与创作者增长分析平台

## 项目简介

本项目是一个面向短视频平台（如快手风格）的数据分析平台，模拟真实用户行为日志，构建完整的大数据离线分析链路，涵盖**数据采集、数仓建模、离线分析、机器学习预测、交互式可视化**。通过用户价值分层、创作者潜力识别和流失预警，为运营决策提供数据支持。

## 技术栈

| 类别 | 技术 |
|------|------|
| 大数据生态 | Hadoop (HDFS/YARN)、Hive、HBase、Spark |
| 开发语言 | Python (数据模拟)、Scala (Spark分析)、SQL |
| 可视化 | Streamlit、Plotly |
| 数据库 | MySQL (结果存储) |
| 环境 | VMware Ubuntu 22.04、Git |

## 系统架构
数据生成 (Python) → HDFS → Hive (ODS/DWD) → Spark SQL 分析 → MySQL 结果表 → Streamlit 仪表板
↘ HBase (创作者维度) ↗

text

- **数据采集**：Python 脚本模拟生成用户行为日志（播放、点赞、评论、分享、关注等），上传至 HDFS。
- **数仓建设**：Hive 外部表关联原始日志，解析 JSON 生成明细表（DWD），采用日期分区优化查询。
- **维度集成**：HBase 存储创作者维度表，Hive 映射实现事实表与维表跨系统关联。
- **离线分析**：Spark SQL 计算用户级、视频级、创作者级指标，实现用户价值分层与流失预警模型。
- **结果存储**：MySQL 存储用户分层、视频指标、创作者指标及流失预测结果。
- **可视化**：Streamlit 构建交互式仪表板，集成 10+ 图表与业务建议。

## 核心功能

### 1. 用户价值分层（基于活跃度与互动）
- 计算总观看时长、互动次数、活跃天数、偏好内容类型。
- 将用户划分为 **高活、中活、低活、流失风险** 四类。
- 输出运营策略建议（如高活用户激励活动、低活用户召回）。

### 2. 内容与创作者分析
- 视频指标：完播率、互动率、总播放量。
- 创作者指标：粉丝增长、平均互动率、内容产出频率。
- 生成热门视频排行榜、创作者影响力散点图。

### 3. 流失预警模型
- 基于用户最近 7 天行为特征（观看时长、互动次数、关注数、活跃天数）。
- 使用 **Spark MLlib** 训练逻辑回归模型，预测用户 7 日内流失概率。
- **AUC 达 0.685**，为精准召回提供依据。

## 数据说明

所有数据均为模拟生成，符合短视频业务场景：
- **用户数**：1000 人
- **视频数**：200 个
- **创作者数**：50 人
- **行为日志**：10 万+ 条（包含播放、点赞、评论、分享、关注）
- **用户分布**：高活 243 人（24.3%）、中活 508 人（50.8%）、低活 232 人（23.2%）、流失风险 17 人（1.7%）
- **总观看时长**：1,480,781 秒
- **人均观看时长**：1481 秒
- **人均互动次数**：29.7 次

## 运行环境要求

- **操作系统**：Ubuntu 22.04（虚拟机或物理机）
- **软件依赖**：
  - Java 8
  - Hadoop 3.4.x
  - Hive 3.1.x
  - HBase 2.5.x
  - Spark 3.5.x
  - MySQL 8.0
  - Python 3.10+ (pandas, pymysql, streamlit, plotly)
- **内存**：建议至少 4GB（虚拟机分配）

## 快速启动指南

### 1. 启动大数据服务
```bash
# 启动 Hadoop HDFS & YARN
start-dfs.sh
start-yarn.sh

# 启动 HBase
start-hbase.sh

# 启动 MySQL（若未运行）
sudo systemctl start mysql
2. 数据准备
生成模拟日志并上传至 HDFS

bash
cd ~/kuaishou_project/python_scripts
python3 generate_kuaishou_log.py > ../data/kuaishou_logs.json
hdfs dfs -mkdir -p /user/$(whoami)/input_kuaishou
hdfs dfs -put ../data/kuaishou_logs.json /user/$(whoami)/input_kuaishou/
3. Hive 数仓构建
进入 Hive 并执行建表语句（见 hive_queries/ 目录）

bash
hive
创建 ODS 外部表、DWD 明细表、HBase 映射表（SQL 脚本已提供）。

4. Spark 分析
启动 Spark Shell 或提交分析脚本

bash
spark-submit --master local[*] src/ml/train_loss_model.py   # 流失模型
或手动在 Spark Shell 中执行指标计算代码（见 spark_scripts/）。

5. 启动 Streamlit 仪表板
bash
cd dashboard
streamlit run app.py
浏览器访问 http://localhost:8501 查看仪表板。

项目结构
text
kuaishou_project/
├── data/                  # 模拟数据存放目录
├── python_scripts/        # Python 数据生成脚本
├── hive_queries/          # Hive 建表与 ETL SQL
├── spark_scripts/         # Spark 分析脚本（Scala）
├── src/ml/                # 流失预警模型训练脚本
├── dashboard/             # Streamlit 仪表板代码
├── config/                # 配置文件（示例）
├── README.md
└── .gitignore
关键成果
✅ 完整搭建 Hadoop/Hive/HBase/Spark 伪分布式环境，实现从数据采集到可视化的全流程。

✅ 基于 Hive 分层设计（ODS→DWD）与分区策略，查询效率提升 50%。

✅ 打通 Hive 与 HBase，支持事实表与维表跨系统关联。

✅ 实现用户价值分层，高活用户占比 24.3%，贡献总观看时长 1,480,781 秒。

✅ 构建流失预警模型，AUC 达到 0.685，为精准运营提供数据支撑。

✅ 开发 Streamlit 仪表板，集成 10+ 图表，直接输出运营策略与内容趋势洞察。

注意事项
MySQL 密码等敏感信息已通过 .gitignore 排除，请勿提交到公开仓库。

数据均为模拟生成，仅供学习和面试展示使用。

如需调整数据量，可修改 generate_kuaishou_log.py 中的循环次数。

致谢
本项目的技术实现参考了大数据社区和开源项目的优秀实践，感谢所有贡献者。

GitHub 仓库：https://github.com/XS2029/kuaishou-analytics

作者：XS2029
