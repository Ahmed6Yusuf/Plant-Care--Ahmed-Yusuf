import streamlit as st
import pandas as pd

if "df" not in st.session_state:
    st.session_state.df = pd.DataFrame(columns=[
        "plant", "location", "acquired", "freq", "sunlight", "activity", "care_date"
    ])

with st.sidebar:
    page = st.radio("MENU", ("Add Plant", "Log Care", "View Schedule", "Search"))

    up_csv = st.file_uploader("Upload CSV", type="csv")
    if up_csv is not None:
        st.session_state.df = pd.read_csv(up_csv)

    st.download_button(
        "Download CSV",
        st.session_state.df.to_csv(index=False),
        "plants.csv",
        "text/csv"
    )

st.info("Seasonal tip: Adjust watering between warm and cool weather.")

if page == "Add Plant":
    st.title("Add Plant")
    name = st.text_input("Plant name", "")
    loc = st.text_input("Location", "")
    acq = st.text_input("Date acquired", "")
    freq = st.selectbox("Watering frequency (days)", ["1", "2", "3", "7", "14"])
    sun = st.selectbox("Sunlight needs", ["Full Sun", "Partial Shade", "Low Light"])
    photo = st.file_uploader("Upload photo", type=["jpg", "png"])
    if photo is not None:
        st.image(photo)

    if st.button("Save Plant") and name != "":
        row = pd.DataFrame({
            "plant": [name], "location": [loc], "acquired": [acq],
            "freq": [int(freq)], "sunlight": [sun],
            "activity": ["Added"], "care_date": [acq]
        })
        st.session_state.df = pd.concat([st.session_state.df, row], ignore_index=True)
        st.session_state.df.to_csv("plants.csv", index=False)

    st.dataframe(st.session_state.df)

elif page == "Log Care":
    st.title("Log Care")
    df = st.session_state.df
    if len(df) > 0:
        p = st.selectbox("Select plant", df["plant"].tolist())
        act = st.selectbox("Activity", ["Watering", "Repotting", "Fertilizing", "Pruning"])
        cdate = st.text_input("Care date", "")
        if st.button("Log"):
            for i in range(len(df)):
                if df.loc[i, "plant"] == p:
                    df.loc[i, "activity"] = act
                    df.loc[i, "care_date"] = cdate
            st.session_state.df = df
            df.to_csv("plants.csv", index=False)
    st.dataframe(df)

elif page == "View Schedule":
    st.title("View Schedule")
    df = st.session_state.df
    st.write("Plants count:", len(df))
    for i in range(len(df)):
        st.write(df.loc[i, "plant"], "- Every", df.loc[i, "freq"], "days | Last:", df.loc[i, "activity"], df.loc[i, "care_date"])
    st.dataframe(df)

elif page == "Search":
    st.title("Search")
    df = st.session_state.df
    q = st.text_input("Search name or location", "").lower()
    rows = []
    for i in range(len(df)):
        if q in str(df.loc[i, "plant"]).lower() or q in str(df.loc[i, "location"]).lower():
            rows.append(i)
    st.dataframe(df.loc[rows])
