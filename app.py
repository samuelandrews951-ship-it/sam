import streamlit as st
from datetime import date

st.set_page_config(page_title="Happy Anniversary 💕")

st.title("💑 Happy Anniversary 💍")

name1 = st.text_input("Partner 1 Name")
name2 = st.text_input("Partner 2 Name")

anniversary_date = st.date_input("Anniversary Date")

message = st.text_area("Write a special message 💌")

if st.button("Celebrate 🎉"):
    st.balloons()
    st.success(f"💖 Happy Anniversary {name1} & {name2}! 💖")
    st.write("📅 Anniversary Date:", anniversary_date)
    st.write("💌 Message:")
    st.write(message)

st.markdown("---")
st.markdown("✨ *Wishing you a lifetime of love, laughter, and happiness!* ✨")
