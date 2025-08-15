import numpy as np
import pandas as pd
import streamlit as st

# Generating fake data
data = pd.DataFrame(
    {
        "category": ["Smartphone", "Notebook", "Smart TV", "Desktop"],
        "sales": np.random.randint(9, 999, size=4),
        "profit": np.random.randint(9, 999, size=4),
    }
)

st.set_page_config(page_title="Sales by Category Dashboard", layout="wide")

st.title("Streamlit Sales by Category Dashboard")

st.header("Data table")
st.dataframe(data, hide_index=True, use_container_width=True)

st.header("Category Sales Graph")
st.bar_chart(data.set_index("category")["sales"])

st.header("Category Profit Graph")
st.line_chart(data.set_index("category")["profit"])
