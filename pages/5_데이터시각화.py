import os
from pathlib import Path

import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import seaborn as sns
import plotly.express as px

font_path = Path(__file__).resolve().parent.parent / "fonts" / "NotoSansKR-Regular.ttf"
if not font_path.exists():
    raise FileNotFoundError(f"폰트 파일을 찾을 수 없습니다: {font_path}")

fm.fontManager.addfont(str(font_path))
font_name = fm.FontProperties(fname=str(font_path)).get_name()
plt.rcParams["font.family"] = font_name
plt.rcParams["axes.unicode_minus"] = False
sns.set_theme(style="whitegrid", font=font_name)

st.title("📊 간단한 데이터 시각화 예시")
st.write("matplotlib, seaborn, plotly를 사용한 한글 그래프 예시입니다.")

df = pd.DataFrame({
    "월": ["1월", "2월", "3월", "4월", "5월", "6월"],
    "매출": [100, 150, 130, 170, 190, 220],
    "방문자": [40, 55, 50, 65, 70, 85],
    "전환율": [4.0, 5.2, 4.8, 5.5, 6.0, 6.8],
})

st.subheader("1. matplotlib 막대 그래프")
fig, ax = plt.subplots(figsize=(8, 4))
ax.bar(df["월"], df["매출"], color="#4c72b0")
ax.set_title("월별 매출")
ax.set_xlabel("월")
ax.set_ylabel("매출 (단위: 백만 원)")
for i, v in enumerate(df["매출"]):
    ax.text(i, v + 3, str(v), ha="center")
st.pyplot(fig)

st.subheader("2. seaborn 선 그래프")
fig2, ax2 = plt.subplots(figsize=(8, 4))
sns.lineplot(data=df, x="월", y="방문자", marker="o", ax=ax2)
ax2.set_title("월별 방문자 수")
ax2.set_xlabel("월")
ax2.set_ylabel("방문자 수 (단위: 명)")
st.pyplot(fig2)

st.subheader("3. plotly 산점도")
fig3 = px.scatter(
    df,
    x="매출",
    y="전환율",
    size="방문자",
    color="월",
    title="매출 대비 전환율",
    labels={"매출": "매출 (백만 원)", "전환율": "전환율 (%)", "방문자": "방문자 수", "월": "월"},
)
fig3.update_layout(font=dict(family="Nanum Gothic, AppleGothic, Malgun Gothic, sans-serif"))
st.plotly_chart(fig3, use_container_width=True)
