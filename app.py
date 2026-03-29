import streamlit as st
import pandas as pd

from utils_txn import *
from utils_users import *
from utils_ins import *

# Page configuration
st.set_page_config(
    page_title="PhonePe Insights Dashboard",
    page_icon="📊",
    layout="wide"
)

# Cache function to load CSVs efficiently
@st.cache_data
def load_data(path):
    return pd.read_csv(path)


# Sidebar
st.sidebar.title("📊 PhonePe Insights Dashboard")

st.sidebar.markdown("""
An interactive analytics dashboard to explore
- digital payments
- user engagement
- insurance adoption trends across India.
""")

section = st.sidebar.radio(
    "Select Analysis",
    [
        "Payments & Transactions Insights",
        "User Behavior & Engagement",
        "Insurance Performance & Penetration"
    ]
)


# Transactions Section
if section == "Payments & Transactions Insights":

    st.title("💳 Payments & Transactions Insights")

    df_top_states = load_data("../clean_data/eda_txn/top_states.csv")
    df_year_trend = load_data("../clean_data/eda_txn/year_trend.csv")
    df_quarter_trend = load_data("../clean_data/eda_txn/quarter_trend.csv")
    df_category = load_data("../clean_data/eda_txn/category_distribution.csv")
    df_state_category = load_data("../clean_data/eda_txn/state_category.csv")
    df_bottom_states = load_data("../clean_data/eda_txn/bottom_states.csv")
    df_state_growth = load_data("../clean_data/eda_txn/state_growth.csv")
    df_count_vs_amount = load_data("../clean_data/eda_txn/count_vs_amount.csv")
    df_category_growth = load_data("../clean_data/eda_txn/category_growth.csv")
    df_top_districts = load_data("../clean_data/eda_txn/top_districts.csv")
    df_top_pincodes = load_data("../clean_data/eda_txn/top_pincodes.csv")
    df_district_count = load_data("../clean_data/eda_txn/top_districts_count.csv")

    # Dropdown for selecting graph
    txn_option = st.selectbox(
        "Select Graph",
        [
            "Top States",
            "Yearly Trend",
            "Quarterly Trend",
            "Category Distribution",
            "State Category Distribution",
            "Bottom States",
            "State Growth",
            "Count vs Amount",
            "Category Growth",
            "Top Districts",
            "Top Pincodes",
            "Top Districts by Transaction Count"
        ]
    )

    if txn_option == "Top States":
        st.pyplot(plot_top_states(df_top_states))

    elif txn_option == "Yearly Trend":
        st.pyplot(plot_year_trend(df_year_trend))

    elif txn_option == "Quarterly Trend":
        st.pyplot(plot_quarter_trend(df_quarter_trend))

    elif txn_option == "Category Distribution":
        st.pyplot(plot_txn_cat(df_category))

    elif txn_option == "State Category Distribution":
        st.pyplot(plot_state_cat(df_state_category))

    elif txn_option == "Bottom States":
        st.pyplot(plot_bottom_states(df_bottom_states))

    elif txn_option == "State Growth":
        st.pyplot(plot_state_growth(df_state_growth))

    elif txn_option == "Count vs Amount":
        st.pyplot(plot_count_vs_amount(df_count_vs_amount))

    elif txn_option == "Category Growth":
        st.pyplot(plot_cat_growth(df_category_growth))

    elif txn_option == "Top Districts":
        st.pyplot(plot_top_districts(df_top_districts))

    elif txn_option == "Top Pincodes":
        st.pyplot(plot_top_pincodes(df_top_pincodes))

    elif txn_option == "Top Districts by Transaction Count":
        st.pyplot(plot_district_count(df_district_count))


# User Section
elif section == "User Behavior & Engagement":

    st.title("👥 User Behavior & Engagement")

    df_users = load_data("../clean_data/eda_users/state_users.csv")
    df_engagement = load_data("../clean_data/eda_users/users_vs_opens.csv")
    df_ratio = load_data("../clean_data/eda_users/engagement_ratio.csv")
    df_growth = load_data("../clean_data/eda_users/state_growth_users.csv")
    df_district = load_data("../clean_data/eda_users/top_district_users.csv")

    # Dropdown for selecting graph
    user_option = st.selectbox(
        "Select Graph",
        [
            "Top States",
            "Bottom States",
            "Users vs App Opens",
            "Top Engagement Ratio",
            "Bottom Engagement Ratio",
            "State Growth",
            "Top Districts"
        ]
    )

    if user_option == "Top States":
        st.pyplot(plot_user_top_states(df_users))

    elif user_option == "Bottom States":
        st.pyplot(plot_user_bottom_states(df_users))

    elif user_option == "Users vs App Opens":
        st.pyplot(plot_user_app_opens(df_engagement))

    elif user_option == "Top Engagement Ratio":
        st.pyplot(plot_user_engagement_ratio(df_ratio))

    elif user_option == "Bottom Engagement Ratio":
        st.pyplot(plot_user_bottom_engagement_ratio(df_ratio))

    elif user_option == "State Growth":
        st.pyplot(plot_user_state_growth(df_growth))

    elif user_option == "Top Districts":
        st.pyplot(plot_user_districts(df_district))


# Insurance Section
elif section == "Insurance Performance & Penetration":

    st.title("🛡️ Insurance Performance & Penetration")

    df_top_states_ins = load_data("../clean_data/eda_ins/top_states_insurance.csv")
    df_bottom_states_ins = load_data("../clean_data/eda_ins/bottom_states_insurance.csv")
    df_ins_trend = load_data("../clean_data/eda_ins/insurance_trend.csv")
    df_top_districts_ins = load_data("../clean_data/eda_ins/top_districts_insurance.csv")
    df_top_pincodes_ins = load_data("../clean_data/eda_ins/top_pincodes_insurance.csv")
    df_state_growth_ins = load_data("../clean_data/eda_ins/state_growth_insurance.csv")
    df_ins_penetration = load_data("../clean_data/eda_ins/insurance_penetration.csv")

    # Dropdown for selecting graph
    ins_option = st.selectbox(
        "Select Graph",
        [
            "Top States",
            "Bottom States",
            "Year-Quarter Trend",
            "Top Districts",
            "Top Pincodes",
            "State Growth",
            "Insurance Penetration"
        ]
    )

    if ins_option == "Top States":
        st.pyplot(plot_ins_top_states(df_top_states_ins))

    elif ins_option == "Bottom States":
        st.pyplot(plot_ins_bottom_states(df_bottom_states_ins))

    elif ins_option == "Year-Quarter Trend":
        st.pyplot(plot_ins_year_quarter(df_ins_trend))

    elif ins_option == "Top Districts":
        st.pyplot(plot_ins_top_districts(df_top_districts_ins))

    elif ins_option == "Top Pincodes":
        st.pyplot(plot_ins_top_pincodes(df_top_pincodes_ins))

    elif ins_option == "State Growth":
        st.pyplot(plot_ins_state_growth(df_state_growth_ins))

    elif ins_option == "Insurance Penetration":
        st.pyplot(plot_insurance_penetration(df_ins_penetration))