import streamlit as st
import pandas as pd
import numpy as np

# # if not st.experimental_user.is_logged_in:
if not st.user.is_logged_in:
    if st.button("Log in with Google"):
        st.login("google")  # Initiates Google login
    st.stop()

if st.button("Log out"):
    st.logout()  # Logs the user out

st.markdown(f"Welcome, {st.user.name}!")
# # st.markdown(f"Welcome, {st.experimental_user.name}!")

st.divider()

st.write("Generate sample dataset")

dataset = pd.DataFrame(
    np.random.randn(10,3),          #10 rows, 3 columns
    columns=["col %d" % i for i in range(3)]
)
st.dataframe(dataset)

st.divider()

st.write("Line chart")
# l_chart_data = pd.DataFrame(
#     dataset,
#     columns=["a", "b", "c"]
# )
# st.line_chart(l_chart_data)  #line_chart
# st.line_chart(dataset)  #line_chart

# Allow user to select one or more columns
l_selected_cols = st.multiselect(
    "Select the columns you want to visualize",
    options=dataset.columns,
    default=dataset.columns,  # show all by default
    key="l1"                #unique key for multi-select
)

# Show chart only if at least one column is selected
if l_selected_cols:
    st.line_chart(dataset[l_selected_cols])


st.divider()

st.write("Bar chart")


b_selected_cols = st.multiselect(
    "Select the columns you want to visualize",
    options=dataset.columns,
    default=dataset.columns,    # show all by default
    key="b1"                    #unique key for multi-select
)

# Show chart even if at least one column is selected
if b_selected_cols:
    st.bar_chart(dataset[b_selected_cols])