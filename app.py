import streamlit as st
from query_analyzer import analyze_query
from database import save_analysis, get_analysis_history

st.set_page_config(
    page_title="SQL Query Inspector",
    page_icon="🐔",
    layout="wide"
)

# Sidebar
page = st.sidebar.radio(
    "Navigation",
    ["📄 Analyze Query", "📜 Analysis History"]
)

# -------------------------------
# Analyze Query Page
# -------------------------------

if page == "📄 Analyze Query":

    st.title("🐔 SQL Query Inspector")

    st.write(
        "Paste an SQL query below to review its characteristics and potential performance."
    )

    query = st.text_area(
        "SQL Query",
        height=250,
        placeholder="Example:\nSELECT * FROM employees;"
    )

    if st.button("Analyze Query"):

        if query.strip():

            result = analyze_query(query)

            save_analysis(
                query,
                result["query_type"],
                result["assessment"],
                result["insights"]
            )

            st.success("Analysis Complete!")

            # Query Type
            st.subheader("Query Type")
            st.info(result["query_type"])

            # Assessment
            st.subheader("Overall Assessment")

            if result["assessment"] == "Excellent":
                st.success("🟢 Excellent")

            elif result["assessment"] == "Good":
                st.info("🔵 Good")

            elif result["assessment"] == "Slow":
                st.warning("🟡 Slow")

            elif result["assessment"] == "Risky":
                st.error("🔴 Risky")

            # Insights
            st.subheader("Insights")

            if result["insights"]:
                for insight in result["insights"]:
                    st.markdown(f"- {insight}")
            else:
                st.write("No notable observations.")

            # Original Query
            st.subheader("Submitted Query")
            st.code(query, language="sql")

        else:
            st.warning("Please enter an SQL query.")

# -------------------------------
# History Page
# -------------------------------

elif page == "📜 Analysis History":

    st.title("📜 Analysis History")

    history = get_analysis_history()

    if history:

        st.dataframe(
            history,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No analyses have been performed yet.")