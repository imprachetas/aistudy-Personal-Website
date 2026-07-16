"""Industry tab — renders all roles from data/industry.py"""

import streamlit as st
from data.industry import INDUSTRY
from components.card import render_card


def render_industry() -> None:
    st.markdown('<div class="section-intro">', unsafe_allow_html=True)
    st.markdown(
        '<p class="section-lede">Over five years building production-grade AI and ML systems '
        'across retail supply chain, finance, government infrastructure, and asset management. '
        'I focus on shipping models that move real business metrics, not demos.</p>',
        unsafe_allow_html=True,
    )
    st.markdown('</div>', unsafe_allow_html=True)

    for item in INDUSTRY:
        render_card(item, kind="industry")
