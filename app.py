
import streamlit as st

from without_langchain import summarize_text as summarize_without_langchain
from with_langchain import summarize_text as summarize_with_langchain
from withlangchain import summarize_text as summarizeWwithLangchain



st.set_page_config(
    page_title="Structured Output Demo",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Text Summarizer")
st.caption("Structured Output: OpenAI SDK vs LangChain vs Pydantic")
st.divider()

st.subheader("Enter your text")

user_input = st.text_area(
    "Text to summarize",
    height=200,
    placeholder="Enter your text here..."
)


if st.button("Summarize", type="primary"):

    if not user_input.strip():
        st.warning("Please enter some text.")

    else:
        with st.spinner("Generating summaries..."):

            try:
                openai_result = summarize_without_langchain(user_input)
                langchain_result = summarize_with_langchain(user_input)
                langchain_result2 = summarizeWwithLangchain(user_input)


                st.success("Summarization completed!")

                col1, col2 = st.columns(2)

                # Without LangChain
                with col1:
                    st.subheader("Without LangChain")
                    st.caption("Direct OpenAI SDK")

                    st.markdown("**Summary**")
                    st.write(openai_result["summary"])

                    st.markdown("**Key Points**")
                    for point in openai_result["key_points"]:
                        st.write(f"- {point}")

                    with st.expander("View JSON Response"):
                        st.json(openai_result)

                # With LangChain JSON Schema
                with col2:
                    st.subheader("With LangChain")
                    st.caption("JSON Schema")

                    st.markdown("**Summary**")
                    st.write(langchain_result["summary"])

                    st.markdown("**Key Points**")
                    for point in langchain_result["key_points"]:
                        st.write(f"- {point}")

                    with st.expander("View JSON Response"):
                        st.json(langchain_result)

                # With LangChain Pydantic
                

            except Exception as e:
                st.error(f"An error occurred: {e}")
