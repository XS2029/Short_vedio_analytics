import streamlit as st
import pandas as pd
import pymysql
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# 页面配置
st.set_page_config(page_title="快手数据看板", layout="wide")
st.title("🎥 短视频内容消费分析平台")
st.markdown("---")

# 数据库连接函数
@st.cache_resource
def init_connection():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='344276714',   # 你的MySQL密码
        database='analytics',
        charset='utf8mb4'
    )

conn = init_connection()

# 加载数据函数
@st.cache_data(ttl=600)
def load_data(query):
    return pd.read_sql(query, conn)

# ========== 侧边栏筛选 ==========
st.sidebar.header("筛选条件")
segment_filter = st.sidebar.multiselect(
    "用户分层",
    options=["高活", "中活", "低活", "流失风险"],
    default=["高活", "中活", "低活"]
)

# ========== 加载数据 ==========
# 用户分层数据
user_segments_df = load_data("SELECT * FROM user_segments")

# 视频指标数据
video_metrics_df = load_data("SELECT * FROM video_metrics")

# 创作者指标数据
creator_metrics_df = load_data("SELECT * FROM creator_metrics")

# ========== 核心指标卡片 ==========
col1, col2, col3, col4 = st.columns(4)
with col1:
    total_users = len(user_segments_df)
    st.metric("总用户数", f"{total_users:,}")
with col2:
    high_value = len(user_segments_df[user_segments_df['segment'] == '高活'])
    st.metric("高活用户数", f"{high_value:,}", delta=f"占比{high_value/total_users:.1%}")
with col3:
    avg_watch = user_segments_df['total_watch_duration'].mean()
    st.metric("人均观看时长(秒)", f"{avg_watch:.0f}")
with col4:
    total_plays = video_metrics_df['total_plays'].sum() if not video_metrics_df.empty else 0
    st.metric("总播放量", f"{total_plays:,}")

st.markdown("---")

# ========== 用户分层分布（饼图） ==========
st.subheader("📊 用户分层分布")
seg_counts = user_segments_df.groupby('segment').size().reset_index(name='count')
fig_pie = px.pie(seg_counts, values='count', names='segment', title="用户分层占比")
st.plotly_chart(fig_pie, use_container_width=True)

# ========== 用户活跃度分析 ==========
st.subheader("📈 用户活跃度分析")
col1, col2 = st.columns(2)

with col1:
    # 观看时长分布直方图
    fig_hist = px.histogram(user_segments_df, x='total_watch_duration', nbins=30, 
                            title="用户总观看时长分布")
    st.plotly_chart(fig_hist, use_container_width=True)

with col2:
    # 互动次数箱线图
    fig_box = px.box(user_segments_df, x='segment', y='total_interactions', 
                     title="各分层用户互动次数对比")
    st.plotly_chart(fig_box, use_container_width=True)

# ========== 偏好内容类型分析 ==========
st.subheader("🎬 用户内容偏好")
pref_counts = user_segments_df.groupby('preferred_content_type').size().reset_index(name='count')
fig_bar = px.bar(pref_counts, x='preferred_content_type', y='count', 
                 title="用户偏好内容类型分布")
st.plotly_chart(fig_bar, use_container_width=True)

# ========== 视频指标分析 ==========
st.subheader("🔥 热门视频排行榜")
if not video_metrics_df.empty:
    top_videos = video_metrics_df.nlargest(10, 'total_plays')[['video_id', 'total_plays', 'avg_play_duration', 'completion_rate']]
    st.dataframe(top_videos, use_container_width=True)

    # 完播率与播放量散点图
    fig_scatter = px.scatter(video_metrics_df, x='completion_rate', y='total_plays', 
                             size='avg_play_duration', hover_name='video_id',
                             title="视频完播率 vs 播放量")
    st.plotly_chart(fig_scatter, use_container_width=True)

# ========== 创作者分析 ==========
st.subheader("👑 创作者影响力排行")
if not creator_metrics_df.empty:
    top_creators = creator_metrics_df.nlargest(10, 'total_plays')[['creator_id', 'total_plays', 'video_count', 'avg_interaction_rate', 'current_followers']]
    st.dataframe(top_creators, use_container_width=True)

    # 创作者互动率与粉丝数关系
    fig_bubble = px.scatter(creator_metrics_df, x='current_followers', y='avg_interaction_rate', 
                            size='total_plays', hover_name='creator_id',
                            title="创作者粉丝数 vs 平均互动率")
    st.plotly_chart(fig_bubble, use_container_width=True)

st.markdown("---")
st.caption("数据更新时间：{}".format(datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
