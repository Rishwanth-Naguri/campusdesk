import csv, os
import streamlit as st
from core import ask

st.set_page_config(page_title="CampusDesk")
st.title("CampusDesk")
st.write("Ask about the Build with Adaption hack sprint.")

chat_tab, eval_tab = st.tabs(["Ask", "Test results"])

with chat_tab:
    grounded = st.toggle("Search the event FAQ", value=True)
    question = st.text_input("Your question", max_chars=300,
                             placeholder="When do submissions close?")
    used = st.session_state.get("used", 0)
    if st.button("Get answer", type="primary") and question.strip():
        if used >= 15:
            st.warning("Question limit reached for this session.")
        else:
            st.session_state["used"] = used + 1
            try:
                with st.spinner("Searching"):
                    st.markdown(ask(question, grounded))
            except Exception as e:
                st.error(f"Could not get an answer ({type(e).__name__}). Try again shortly.")

with eval_tab:
    if os.path.exists("data/results.csv"):
        rows = list(csv.DictReader(open("data/results.csv", encoding="utf-8")))
        left, right = st.columns(2)
        for col, key, label in ((left, "model_only", "Model alone"),
                                (right, "with_search", "With FAQ search")):
            col.metric(label, f"{sum(r[key + '_pass'] == 'True' for r in rows)}/{len(rows)}")
        st.dataframe(rows)
    else:
        st.write("Run `python evaluate.py`, then commit data/results.csv.")
