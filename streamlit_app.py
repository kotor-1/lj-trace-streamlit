import streamlit as st
import tempfile
import os

st.set_page_config(page_title="LJ Trace", page_icon="🏃‍♀️", layout="wide")

st.title("🏃‍♀️ LJ Trace - 走り幅跳び解析")
st.markdown("MediaPipe動作解析システム（テスト版）")

# ファイルアップロード
uploaded_file = st.file_uploader("動画をアップロード", type=['mp4', 'avi', 'mov'])

if uploaded_file is not None:
    st.video(uploaded_file)
    
    if st.button("解析開始"):
        st.success("解析機能は準備中です")
        st.balloons()

st.sidebar.info("完全無料で動作中")
