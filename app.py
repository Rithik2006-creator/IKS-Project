import streamlit as st
import requests
import urllib.parse

# --- Page Configuration ---
st.set_page_config(
    page_title="🤖 AI Vaidya the Dosha Finder",
    page_icon="🌿",
    layout="centered"
)

if "page" not in st.session_state:
    st.session_state.page = "chat_page"

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Namaste! Describe how you are feeling or your symptoms, and I will query the Ayurvedic API for your Dosha classification."}
    ]

if "final_result" not in st.session_state:
    st.session_state.final_result = None

API_BASE_URL = "https://daughter-hat-exhibit-advertising.trycloudflare.com/chat"

#  PAGE 1: 
if st.session_state.page == "chat_page":
    st.title("🤖 AI Vaidya the Dosha Finder")
    st.write("Type your health issues or bodily traits below to classify via API.")

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_input = st.chat_input("E.g., feeling my throat sour...")

    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        
        #  API CALL INTEGRATION 
        try:
            encoded_input = urllib.parse.quote(user_input)
            api_url_path = f"{API_BASE_URL}/{encoded_input}"
            
            response = requests.get(api_url_path, timeout=15)
            
            if response.status_code == 200:
          
                response_text = response.text.strip()
                
              
                mock_classification = "Ayurvedic Analysis Result"
                mock_traits = response_text
            else:
                mock_classification = "API Error Response"
                mock_traits = f"Server returned status code {response.status_code}. Response text: {response.text}"
                
        except requests.exceptions.RequestException as e:
            mock_classification = "Connection Error"
            mock_traits = f"Could not connect to API endpoint: {e}"

        st.session_state.final_result = {
            "Classification": mock_classification,
            "Traits": mock_traits
        }
        st.session_state.page = "result_page"
        st.rerun()


# --- PAGE 2: CLASSIFICATION & SYMPTOMS DISPLAY ONLY 
elif st.session_state.page == "result_page":
    st.title("📊 Diagnostic Results")
    
    if st.session_state.final_result:
        res = st.session_state.final_result
        dosha_name = res["Classification"]
        traits = res["Traits"]

        st.success(f"### Classification / Condition: **{dosha_name}**")
        
        st.markdown("---")
        st.subheader("📝 Description & Symptoms")
        st.info(traits)

        if st.button("🔄 Start Over / New Inquiry"):
            st.session_state.messages = [
                {"role": "assistant", "content": "Namaste! Let's start over. Describe your health problem or traits freely below."}
            ]
            st.session_state.final_result = None
            st.session_state.page = "chat_page"
            st.rerun()
    else:
        st.error("No results found. Please complete the chat evaluation first.")
        if st.button("Go Back to Chat"):
            st.session_state.page = "chat_page"
            st.rerun()