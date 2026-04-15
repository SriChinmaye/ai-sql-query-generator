import streamlit as st
import requests

# Set page title
st.title("AI Powered SQL Query Generator")

# Input text box
query_input = st.text_input("Enter your natural language query:")

# Generate SQL
if st.button("Generate SQL"):
    try:
        response = requests.post(
            "http://127.0.0.1:8000/generate_sql/",
            json={"query": query_input}
        )
        response.raise_for_status()

        data = response.json()
        sql_query = data.get("sql_query", "Error generating SQL query.")

        st.code(sql_query, language="sql")

        # Store SQL
        st.session_state["generated_sql"] = sql_query

    except Exception as e:
        st.error(f"Error: {e}")

# Execute SQL
if "generated_sql" in st.session_state:
    if st.button("Execute SQL"):
        try:
            response = requests.post(
                "http://127.0.0.1:8000/execute_sql/",
                json={"sql": st.session_state["generated_sql"]}   # ✅ FIXED
            )
            response.raise_for_status()

            data = response.json()
            result = data.get("results", [])
            optimization_tips = data.get("optimization_tips", "No optimization tips.")

            st.subheader("Query Results:")
            st.write(result)

            st.subheader("Optimization Tips:")
            st.write(optimization_tips)

        except Exception as e:
            st.error(f"Execution Error: {e}")
            