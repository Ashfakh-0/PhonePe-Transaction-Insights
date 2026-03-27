# importing required library
import streamlit as st # builds the web app
import pandas as pd # # handles data as tables
import plotly.express as px # creates charts
from sqlalchemy import create_engine  # connects to MySQL
import matplotlib.pyplot as plt
from streamlit_extras.metric_cards import style_metric_cards

#---------------------------------------------------------#
#PAGE SETUP

st.set_page_config(
    page_title = "Phonepe Dashboard", # browser tab title
    page_icon= "📱", # browser tab Icon
    layout = "wide"   # use full screen width
)

# DATABASE CONNECTION
# @st.cache_resource means:
# "Connect to database only ONCE and reuse it"
# Without this, it reconnects on every click — very slow
@st.cache_resource
def get_engine():
    return create_engine("mysql+mysqlconnector://root:root@localhost/phonepe_db")
#------------------------------------------------------------------------------------

# QUERY RUNNER
# ====================================================
# @st.cache_data means:
# "Run this query only ONCE and save the result"
# Same query won't hit database again — much faster!
@st.cache_data
def run_query(sql):
    return pd.read_sql(sql, get_engine())
#-----------------------------------------------------

#SIDE BAR
# --- SIDEBAR IMPLEMENTATION ---
with st.sidebar:
    # We replace st.title with a custom markdown div to allow flex alignment
    logo_url = "https://uxwing.com/wp-content/themes/uxwing/download/brands-and-social-media/phonepe-icon.png"

    st.markdown(
        f"""
        <div style="display: flex; align-items: center; gap: 12px;">
            <h1 style="margin: 0; font-size: 2rem;">PhonePe</h1>
            <img src="{logo_url}" width="35" style="margin-top: 6px;">
        </div>
        <div style="margin-top: -5px; margin-bottom: 20px;">
            <span style="font-size: 14px; color: #9ea3b0; font-weight: 500;">
                Digital Payments Guide
            </span>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")
    
# st.sidebar.radio creates clickable menu options
# The selected option gets stored in 'page' variable
page = st.sidebar.radio("Navigate to↔️",[
                        "Home🏡",
                        "Transaction💳",
                        "Users👥",
                        "Insurance🛡️",
                        "Trends📈",
                        "Insights💡"])

# When user clicks "💳 Transactions" <---> page = "💳 Transactions"
#---------------------------------------------------------------------

# PAGE 1 — HOME
# 'if page ==' checks which sidebar option is selected
# and shows the matching content

if page == "Home🏡":

    #Title at the top of the page
    # st.title("PhonePe Dashboard🟦")
    # 2. THE HEADER SECTION (Insert the code here)
    logo_url = "https://uxwing.com/wp-content/themes/uxwing/download/brands-and-social-media/phonepe-icon.png"

    st.markdown(
    f"""
    <div style="display: flex; align-items: center;gap: 0px">
        <h1 style="margin: 0;">PhonePe Dashboard</h1>
        <img src="{logo_url}" width="50">
    </div>
    <hr style="margin-top: 5px; margin-bottom: 20px; border: 0; border-top: 1px solid #3d4156;">
    <h3 style="margin-top: -15px; color: #9ea3b0;">India's Digital Payment Insights</h3>
    <hr style="margin-top: 5px; margin-bottom: 20px; border: 0; border-top: 1px solid #3d4156;">
    """,
    unsafe_allow_html=True
)

    # st.markdown("### India's Digital Payment Insights")
    # st.markdown("---")

 # Run 4 queries to get summary numbers

    total_amount = run_query("SELECT ROUND(SUM(transaction_amount)) AS val FROM aggregated_transaction")
    total_count = run_query("SELECT SUM(transaction_count) AS val FROM aggregated_transaction")
    total_users = run_query("SELECT SUM(registered_user) AS val FROM map_user")
    total_policies = run_query("SELECT SUM(insurance_count) AS val FROM aggregated_insurance")
    import streamlit as st


# st.columns(4) creates 4 equal boxes side by side
    col1, col2, col3, col4 = st.columns(4)

# st.metric shows a number with a label
# f"..." is an f-string — it puts the value inside the text
# /1e9 divides by 1 billion → shows as "B"
# /1e6 divides by 1 million → shows as "M"
    col1.metric("Total Amount💵", f"{total_amount['val'][0]/1e9:.2f}B")
    col2.metric("Total Transactions💳",f"{total_count['val'][0]/1e6:.2f}M")
    col3.metric("Registered Users👥",f"{total_users['val'][0]/1e6:.2f}M")
    col4.metric("Insurance Policies🛡️",f"{total_policies['val'][0]/1e6:.2f}M")

    # This one line styles all metrics on the page into cards!
    style_metric_cards(background_color="#101214", border_left_color="#31333F",box_shadow=True,border_color="#1E293B")

    st.markdown("---")
    st.markdown("""
    ### 👋 Welcome!
    Use the **sidebar on the left** to explore:
    -  **Transactions**💳 — state wise and type wise analysis
    -  **Users**👥  — phone brands and registered users
    -  **Insurance**🛡️  — insurance growth and performance
    -  **Trends**📊  — yearly and quarterly trends
    -  **Insights**💡  — business recommendations
    """)


# -------------------------------------------------------------------------------------

# PAGE 2 — TRANSACTIONS
# 'elif' means "else if" — only runs if this page is selected


elif page == "Transaction💳":
    # 'elif' means "else if" — only runs if this page is selected

    st.title("Transaction Analysis🔎")
    st.markdown("---")

    # ── Chart 1: Top 10 States ──────────────────────
    st.subheader("Top 10 States by Transaction Amount")

    q1 = run_query("""
        SELECT state,
               ROUND(SUM(transaction_amount)) AS total_amount
        FROM aggregated_transaction
        GROUP BY state
        ORDER BY total_amount DESC
        LIMIT 10
    """)

    # px.bar creates a bar chart
    # x = horizontal axis
    # y = vertical axis
    # color = color intensity based on value
    # text = show value on each bar
    fig1 = px.bar(
        q1,
        x="state",
        y="total_amount",
        color="total_amount",
        color_continuous_scale="Blues",
        text="total_amount",
        labels={"state": "State", "total_amount": "Total Amount (₹)"}
    )
    # texttemplate formats the number shown on bar
    # ".2s" means show in short form like 1.2B or 500M
    fig1.update_traces(texttemplate="%{text:.2s}", textposition="outside")
    fig1.update_layout(xaxis_tickangle=-45, coloraxis_showscale=False)

    # use_container_width=True makes chart fill full width
    st.plotly_chart(fig1, use_container_width=True)

    st.markdown("---")

    # chart-2

    st.subheader("Most Popular Transaction Type")
    q2=run_query("""
                SELECT transaction_type,
                SUM(transaction_count) AS total_transactions
                FROM aggregated_transaction
                GROUP BY transaction_type
                ORDER BY total_transactions DESC""")

    # two columns side by side
    col1, col2 = st.columns(2)

    plt.figure(figsize=(10,5))
    fig2a=px.pie(
                q2,
                names = "transaction_type",
                values = "total_transactions",
                hole = 0.4, # makes it a donut chart
                color_discrete_sequence=px.colors.qualitative.Set3
                )
    fig2a.update_traces(textposition = "outside", textinfo= "percent+label")
    col1.plotly_chart(fig2a, use_container_width= True)

       # Bar chart on right
    fig2b = px.bar(
        q2,
        x="transaction_type",
        y="total_transactions",
        color="transaction_type",
        text="total_transactions",
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    fig2b.update_traces(texttemplate="%{text:.2s}", textposition="outside")
    fig2b.update_layout(xaxis_tickangle=-45, showlegend=False)
    col2.plotly_chart(fig2b, use_container_width=True)

    st.markdown("---")

     # chart 3:
    st.subheader("Top 10 Pincodes by Transaction Amount")

    q3 = run_query("""
        SELECT pincode, state,
               ROUND(SUM(transaction_amount)) AS total_amount
        FROM top_transaction
        GROUP BY pincode, state
        ORDER BY total_amount DESC
        LIMIT 10
    """)

    fig3 = px.bar(
        q3,
        x="total_amount",
        y="pincode",
        orientation="h",    # horizontal bar chart
        color="total_amount",
        color_continuous_scale="Teal",
        text="total_amount",
        labels={"total_amount": "Total Amount (₹)", "pincode": "Pincode"}
    )
    fig3.update_traces(texttemplate="%{text:.2s}", textposition="outside")
    fig3.update_layout(
        yaxis={"categoryorder": "total ascending"},
        coloraxis_showscale=False
    )
    st.plotly_chart(fig3, use_container_width=True)
    

#--------------------------------------------------------------------------------------
#chart-4

elif page == "Users👥":

    st.title("User Analysis🔎")
    st.markdown("---")

    st.subheader("Most Popular Phone Brands")


    q4=run_query("""
                SELECT brand,
                SUM(user_count) AS total_users
                FROM aggregated_user
                GROUP BY brand
                ORDER BY total_users""")

    fig4=px.bar(
            q4,
            x="total_users",
            y="brand",
            orientation="h",
            color="total_users",
            color_continuous_scale="Oranges",
            text="total_users"
    )

    fig4.update_traces(texttemplate="%{text:.2f}", textposition="outside")
    fig4.update_layout(yaxis={"categoryorder":"total ascending"},coloraxis_showscale=False)

    st.plotly_chart(fig4, use_container_width=True)

    st.markdown("---")

     # ── Chart 5
    st.subheader("Top 10 States by Registered Users")

    q5 = run_query("""
        SELECT state,
               SUM(registered_user) AS total_users
        FROM map_user
        GROUP BY state
        ORDER BY total_users DESC
        LIMIT 10
    """)

    fig5 = px.bar(
        q5,
        x="state",
        y="total_users",
        color="total_users",
        color_continuous_scale="Purples",
        text="total_users"
    )
    fig5.update_traces(texttemplate="%{text:.2s}", textposition="outside")
    fig5.update_layout(xaxis_tickangle=-45, coloraxis_showscale=False)
    st.plotly_chart(fig5, use_container_width=True)

    #---------------------------------------------------------------------

# Insurance page
#chart -6
elif page == "Insurance🛡️":
    
    st.title("Insurance Analysis🔎")
    st.markdown("---")


    st.subheader("Top 10 State by Insurance Amount")



    q6= run_query("""
                SELECT state,
                       ROUND(SUM(insurance_amount)) AS total_amount
                       FROM aggregated_insurance
                       GROUP BY state
                       ORDER BY total_amount DESC
                       LIMIT 10""")
    
    col1,col2=st.columns(2)

    fig6a=px.bar(
        q6,
        x="state",
        y="total_amount",
        color="total_amount",
        color_continuous_scale="Oranges",
        text="total_amount" )

    fig6a.update_traces(texttemplate="%{text:.2f}",textposition="outside")
    fig6a.update_layout(xaxis_tickangle=-45, coloraxis_showscale=False)
    col1.plotly_chart(fig6a, use_container_width=True)

    fig6b=px.pie(
            q6,
            names="state",
            values="total_amount",
            hole = 0.4,
            color_discrete_sequence=px.colors.qualitative.Pastel
    )

    fig6b.update_traces(textposition="outside", textinfo="percent+label")
    col2.plotly_chart(fig6b, use_container_width=True)

    st.markdown("---")

#--------------------------------------------------------------------------
#chart-7

    st.subheader("Top 10 Districts by Insurance Amount")

    q7 = run_query("""
        SELECT district, state,
               ROUND(SUM(insurance_amount)) AS total_amount
        FROM map_insurance
        GROUP BY district, state
        ORDER BY total_amount DESC
        LIMIT 10
    """)

    fig7 = px.bar(
        q7,
        x="total_amount",
        y="district",
        orientation="h",
        color="total_amount",
        color_continuous_scale="Greens",
        text="total_amount"
    )
    fig7.update_traces(texttemplate="%{text:.2s}", textposition="outside")
    fig7.update_layout(
        yaxis={"categoryorder": "total ascending"},
        coloraxis_showscale=False
    )
    st.plotly_chart(fig7, use_container_width=True)


    # PAGE 5 — TRENDS
# ====================================================
elif page == "Trends📈":

    st.title("Trends Over Time📈")
    st.markdown("---")

    # chart-8
    st.subheader("Year Wise Transaction Growth")

    q8 = run_query("""
        SELECT year,
               ROUND(SUM(transaction_amount)) AS total_amount,
               SUM(transaction_count)         AS total_transactions
        FROM aggregated_transaction
        GROUP BY year
        ORDER BY year ASC
    """)

    col1, col2 = st.columns(2)

    fig8a = px.line(
        q8, x="year", y="total_amount",
        markers=True,
        title="Amount Growth",
        color_discrete_sequence=["blue"]
    )
    fig8a.update_traces(line=dict(width=3))
    fig8a.update_layout(xaxis=dict(tickmode="linear"))

    fig8b = px.line(
        q8, x="year", y="total_transactions",
        markers=True,
        title="Transaction Count Growth",
        color_discrete_sequence=["coral"]
    )
    fig8b.update_traces(line=dict(width=3))
    fig8b.update_layout(xaxis=dict(tickmode="linear"))

    col1.plotly_chart(fig8a, use_container_width=True)
    col2.plotly_chart(fig8b, use_container_width=True)

    st.markdown("---")


     # ── Chart 2: Quarterly Trend ────────────────────
    st.subheader("Quarter Wise Transaction Trend")

    q9 = run_query("""
        SELECT quarter,
               ROUND(SUM(transaction_amount)) AS total_amount
        FROM aggregated_transaction
        GROUP BY quarter
        ORDER BY quarter ASC
    """)

    # Map numbers to readable quarter labels
    q9["quarter"] = q9["quarter"].map({
        1: "Q1 Jan-Mar",
        2: "Q2 Apr-Jun",
        3: "Q3 Jul-Sep",
        4: "Q4 Oct-Dec"
    })

    fig9 = px.bar(
        q9,
        x="quarter",
        y="total_amount",
        color="total_amount",
        color_continuous_scale="Reds",
        text="total_amount"
    )
    fig9.update_traces(texttemplate="%{text:.2s}", textposition="outside")
    fig9.update_layout(coloraxis_showscale=False)
    st.plotly_chart(fig9, use_container_width=True)

    st.markdown("---")

    #Chart- Insurance Growth 
    st.subheader("Insurance Growth Year by Year")

    q10 = run_query("""
        SELECT year,
               SUM(insurance_count)         AS total_policies,
               ROUND(SUM(insurance_amount)) AS total_amount
        FROM aggregated_insurance
        GROUP BY year
        ORDER BY year ASC
    """)

    fig10 = px.line(
        q10, x="year",
        y=["total_policies", "total_amount"],
        markers=True,
        title="Insurance Growth"
    )
    fig10.update_layout(xaxis=dict(tickmode="linear"))
    st.plotly_chart(fig10, use_container_width=True)


# ====================================================
# PAGE 6 — INSIGHTS
# ====================================================
elif page == "Insights💡":

    st.title("Business Insights💡 & Recommendations")
    st.markdown("---")

    # st.success → green box
    # st.info    → blue box
    # st.warning → yellow box
    # st.error   → red box

    st.subheader("📌 Key Findings")

    st.info("""
    💳 **Transactions:**
     Maharashtra, Telangana, and Karnataka handle most of PhonePe’s transactions.
     Merchant payments payments are the most common,
     and the highest activity always happens during the Q4 festive season.
    """)

    st.info("""
    👥 **Users:**
     Xiaomi and Samsung phones are the most commonly used devices for PhonePe.
     In many states, a lot of people have registered,
     but they are not actively using the app, which means there are many inactive users who can be reactivated.
    """)

    st.info("""
    🛡️ **Insurance:**
     Insurance is the fastest-growing feature on PhonePe since it was launched in 2020.
     However, it is mainly used in only a few states,
     which means there is a big opportunity to grow this feature across the rest of India.
    """)

    st.markdown("---")
    st.subheader("✅ Recommendations")

    st.success("Deepen merchant partnerships in top states to maintain dominance.")
    st.success("Run campaigns (offers, notifications, reminders) to encourage inactive users to start using the app again.")
    st.success("Get servers ready and offer special deals during the busy festival season (Q4) to handle high traffic.")
    st.success("Make sure the app runs smoothly, especially on popular phones like Xiaomi and Samsung.")
    st.success("Promote insurance features more in states where people are not using them much.")
    st.success("Focus marketing on specific local areas (districts and pincodes) to get better results.")

    st.markdown("---")
    st.subheader("🎯 Summary")

    st.warning("""
     PhonePe should focus on bringing inactive users back, growing its network of merchants,
     getting ready for the busy festive seasons,
     and strongly promoting its insurance services to achieve steady growth across all states and different types of users in India.
    """)

# ====================================================
# FOOTER
# ====================================================
st.markdown("---")
st.markdown(
    "<center>Built with Streamlit | PhonePe Pulse Data Analysis</center>",
    unsafe_allow_html=True
    # unsafe_allow_html=True allows HTML tags like <center>
)
