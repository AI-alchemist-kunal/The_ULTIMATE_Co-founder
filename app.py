import streamlit as st
import os
from dotenv import load_dotenv
from backend import run_cofounder_crew

# Load environment variables
load_dotenv()

# Configure the visual layout of the page
st.set_page_config(page_title="The_ULTIMATE_Co-Founder", page_icon="👥", layout="centered")

st.title("👥 Digital Co-Founding Team")
st.markdown("Enter your current focus area for the food court platform below to generate specs and strategy.")

# Text input for your idea
idea_input = st.text_area(
    "What specific module or feature are we strategizing today?", 
    value="A unified digital ordering and branding platform for mall food courts.",
    height=100
)

# Execution button on Streamlit
if st.button("Consult the Team"):
    if not os.environ.get("GROQ_API_KEY"):
        st.error("Missing GROQ_API_KEY. Please check your .env file.")
    else:
        # Show a loading spinner while the agents work
        with st.spinner("The AI team is researching and drafting the spec... this takes about 60-90 seconds."):
            try:
                # Call the CrewAI backend
                final_strategy = run_cofounder_crew(idea_input)
                
                # Display the results
                st.success("Strategy Session Complete!")
                st.markdown("### Final Product Specification")
                st.write(final_strategy)
            except Exception as e:
                st.error(f"An error occurred: {e}")