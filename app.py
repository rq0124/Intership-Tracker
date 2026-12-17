from datetime import date
import streamlit as st
from database import add_internship, get_internship
import pandas as pd

st.title("Internship Tracker")
st.subheader("Add an Internship")

company = st.text_input("Company Name")
position = st.text_input("Position")
location = st.text_input("Location")

status = st.selectbox(
    "Status",
    ("Applied", "Apply Later")
)

date_applied = st.date_input("Date Applied", value=date.today(), format="MM/DD/YYYY")

description = st.text_input("Description/Note", placeholder="goated job :3")

add_job = st.button("Add to List")


if add_job == True:
    add_internship(company, position, location, status, date_applied.isoformat(), description)
    st.success("Internship successfully added!")

internship = get_internship()

st.dataframe(internship, hide_index=True)







