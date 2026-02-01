import streamlit as st
import pandas as pd
import plotly.express as px

st.sidebar.title("概要と目的")
st.sidebar.write("本アプリは日本における各年齢の人口が令和2年までにどのように増減しているかを調べられるという目的のもと作成された")
st.sidebar.title("使用方法")
st.sidebar.write("閲覧したい情報を選択することによってそれぞれの割合が表示され、男女計の場合は年齢を指定するとともに、表示したい月数を指定することによりグラフを表示することができる")

df = pd.read_csv("data1.csv")
# サイドバー
mode = st.sidebar.radio("表示を選んでください", ["男（%）", "女（%）", "男女計（%）"])

# 男女計（%）の折れ線グラフ
if mode == "男女計（%）":

    st.title("男女計割合－総人口（各月１日現在）-令和２年国勢調査基準-")
    # 年齢区分を選択
    age = st.sidebar.selectbox("年齢区分", df["年齢3区分//男女別"].unique())

    # スライダーで何ヶ月分を見るか
    months = st.sidebar.slider("表示する月数", 3, 50, 12)

    # 選んだ年齢区分
    d = df[df["年齢3区分//男女別"] == age].sort_values("時間軸（年月日）")

    # 月のみ表示する
    d = d.tail(months)

    fig = px.line(d, x="時間軸（年月日）", y="男女計（%）",
                  title=f"男女計（%）の推移（{age}）", markers=True)
    st.plotly_chart(fig, use_container_width=True)

# 男か女なら円グラフ
else:
    st.title("男女別平均割合（2021年12月~2026年1月）-令和2年国勢調査基準-")
    fig = px.pie(
        df,
        names="年齢3区分//男女別",
        values=mode,
        title=f"{mode} の割合"
    )
    st.plotly_chart(fig, use_container_width=True)
