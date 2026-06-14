import streamlit as st
import google.generativeai as genai
import os

# 1. API Configuration
if "GEMINI_API_KEY" in os.environ:
    genai.configure(api_key=os.environ["GEMINI_API_KEY"])


# 2. Page Architecture & Layout
st.set_page_config(
    page_title="Prompt Craft Studio",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)



# Initialize Session State
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# --- SIDEBAR ---
with st.sidebar:
    st.markdown("### ⚙️ LLM Tuning Engine")

    mode = st.selectbox(
        "Select Transformation Mode:",
        ["Explain Like I'm 5 (ELI5)", "Professional Rewrite", "Study Plan Generator"],
        help="Choose how the AI should reconstruct your input text."
    )

    temperature = st.slider(
        "Creativity Control (Temperature):",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1,
        help="0.0 is strict and factual. 1.0 is highly creative and expressive."
    )

    st.markdown("---")

    st.markdown("### 📜 Chat History")
    if st.session_state.chat_history:
        for index, item in enumerate(reversed(st.session_state.chat_history)):
            with st.container(border=True):
                st.markdown(f"**{item['mode']}**")
                st.caption(f"🎯 Temp: {item['temperature']} | `{item['input'][:25]}...`")

        st.markdown(" ")
        if st.button("Clear History 🗑️", use_container_width=True):
            st.session_state.chat_history = []
            st.rerun()
    else:
        st.caption("No active iterations yet.")


# --- MAIN INTERFACE ---
st.markdown("# ⚡ Prompt Craft Studio")
st.markdown("An advanced playground demonstrating systemic prompt modification and configuration tuning.")
st.markdown("---")

col_input, col_output = st.columns([1, 1.2], gap="large")

with col_input:
    st.markdown("### 📥 Input Workspace")

    with st.container(border=True):
        user_input = st.text_area(
            "What concept or text are we transforming today?",
            placeholder="Type or paste your topic, notes, or raw text here...",
            height=200,
            label_visibility="collapsed"
        )

        char_count = len(user_input)
        st.caption(f"Character Count: {char_count} | Estimated Tokens: {int(char_count / 4)}")

        transform_btn = st.button("Transform Prompt ✨", type="primary", use_container_width=True)


def build_engineered_prompt(user_text, selected_mode):
    if selected_mode == "Explain Like I'm 5 (ELI5)":
        return (
            "[SYSTEM: Act as an elite early-childhood educator. Break down complex jargon into intuitive analogies.]\n\n"
            f"Please explain this concept using language a 5-year-old can naturally grasp:\n\"{user_text}\""
        )
    elif selected_mode == "Professional Rewrite":
        return (
            "[SYSTEM: Act as a corporate executive communications specialist. Tone must be assertive, polite, clear, and perfectly formatted.]\n\n"
            f"Upgrade the vocabulary and corporate structure of the following text:\n\"{user_text}\""
        )
    elif selected_mode == "Study Plan Generator":
        return (
            "[SYSTEM: Act as an academic dean and veteran performance coach. Provide explicit milestones, sequence dependencies, and actionable goals.]\n\n"
            f"Design a comprehensive, chronological study strategy to master this target subject matter:\n\"{user_text}\""
        )
    return user_text


if transform_btn:
    if not user_input.strip():
        st.error("⚠️ Input is empty!")
    else:
        with st.spinner("Please wait for a moment..."):
            try:
                final_prompt = build_engineered_prompt(user_input, mode)

                model = genai.GenerativeModel("gemini-2.5-flash")

                response = model.generate_content(
                    final_prompt,
                    generation_config=genai.types.GenerationConfig(
                        temperature=temperature
                    )
                )

                st.session_state.chat_history.append({
                    "mode": mode,
                    "input": user_input,
                    "engineered_prompt": final_prompt,
                    "output": response.text,
                    "temperature": temperature
                })
                st.rerun()

            except Exception as e:
                st.error(f"❌ Connection error: {e}")

with col_output:
    st.markdown("### 📤 Output Lab")

    if st.session_state.chat_history:
        latest_turn = st.session_state.chat_history[-1]

        tab_response, tab_inspector = st.tabs(["✨ Crafted Response", "🔍 Prompt Inspector"])

        with tab_response:
            with st.container(border=True):
                st.markdown(latest_turn['output'])

        with tab_inspector:
            st.info("This is the exact string passed to the Gemini model behind the scenes after processing your instructions:")
            st.code(latest_turn['engineered_prompt'], language="text")
            st.caption(f"Model Run Configuration: Temperature={latest_turn['temperature']}")
    else:
        with st.container(border=True):
            st.markdown("<br><br>Your formatted output will display here once you hit <b>Transform Prompt</b>.</center><br><br>", unsafe_allow_html=True)