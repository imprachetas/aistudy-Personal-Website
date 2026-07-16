"""Education tab — renders all entries from data/education.py"""

import streamlit as st
from data.education import EDUCATION
from components.card import render_card


def render_education() -> None:
    st.markdown('<div class="section-intro">', unsafe_allow_html=True)
    st.markdown(
        '<p class="section-lede">Formal training across India\'s premier research institute '
        '(IISc Bangalore), a top engineering college (DTU Delhi), and an executive program at '
        'the University of Cambridge. Strong foundation in statistics, optimization, and '
        'applied machine learning.</p>',
        unsafe_allow_html=True,
    )
    st.markdown('</div>', unsafe_allow_html=True)

    for item in EDUCATION:
        render_card(item, kind="education")
