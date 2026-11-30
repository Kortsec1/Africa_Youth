"""실행: streamlit run integration/app.py"""
from datetime import datetime, timezone

import streamlit as st

from detection import show_detection
from live import show_live

st.set_page_config(page_title='Shadow AI 탐지', layout='wide')
st.title('Shadow AI 탐지')

mode = st.radio('보기', ['의심 동작 탐지', '내 PC 실시간'],
                horizontal=True, label_visibility='collapsed')

if mode == '내 PC 실시간':
    show_live()
else:
    if st.session_state.get('live_running', False):
        st.session_state.live_ended = datetime.now(timezone.utc)
        st.session_state.live_running = False
    show_detection()
