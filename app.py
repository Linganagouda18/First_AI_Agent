import streamlit as st
import json
from main import run_research

st.set_page_config(page_title="AI Research Agent", layout="wide")

st.title("🔍 AI Research Assistant")
st.write("Ask anything and get structured research output!")

query = st.text_input("Enter your research topic:")

if st.button("Research"):
    if query:
        with st.spinner("Thinking... 🤖"):
            result = run_research(query)

   
        if isinstance(result, dict) and "error" in result:
            st.error("Parsing Error ❌")
            st.write(result["raw"])

        else:
            # ✅ Display Output
            st.subheader("📌 Topic")
            st.write(result.topic)

            st.subheader("📝 Summary")
            st.write(result.summary)

            st.subheader("🔗 Sources")
            for src in result.sources:
                st.write(f"- {src}")

            st.subheader("🛠 Tools Used")
            st.write(", ".join(result.tools_used))

         
            # 🔽 DOWNLOAD SECTION
           

            st.divider()
            st.subheader("⬇️ Download Results")

            # ✅ Create JSON data
            output_data = {
                "input_query": query,
                "topic": result.topic,
                "summary": result.summary,
                "sources": result.sources,
                "tools_used": result.tools_used
            }

            json_data = json.dumps(output_data, indent=4)

            # ✅ Create TEXT data
            text_data = f"""
Query: {query}

Topic: {result.topic}

Summary:
{result.summary}

Sources:
{chr(10).join(result.sources)}

Tools Used:
{", ".join(result.tools_used)}
"""

            # 🔹 Download JSON
            st.download_button(
                label="📥 Download as JSON",
                data=json_data,
                file_name="research_output.json",
                mime="application/json"
            )

            # 🔹 Download TEXT
            st.download_button(
                label="📄 Download as TXT",
                data=text_data,
                file_name="research_output.txt",
                mime="text/plain"
            )

    else:
        st.warning("Please enter a query")