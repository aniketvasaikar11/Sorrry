import streamlit as st
import random

# 1. Page Configuration
st.set_page_config(page_title="Please Forgive Me?", page_icon="🥺", layout="centered")

# 2. Custom CSS to force the Pink Theme & Floating Hearts
st.markdown("""
    <style>
    /* Background Color */
    .stApp {
        background-color: #ffe4e6;
    }
    
    /* Hide Header/Footer */
    header {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Custom Title Font */
    h1 {
        font-family: 'Fredoka', sans-serif;
        color: #e11d48;
        text-align: center;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. Session State Management
if 'accepted' not in st.session_state:
    st.session_state.accepted = False
if 'no_count' not in st.session_state:
    st.session_state.no_count = 0

# 4. Content Logic
def main():
    # List of phrases for the 'No' button
    phrases = [
        "No", "Are you sure?", "Really sure?", "Think again!", 
        "Last chance!", "Surely not?", "You might regret this!", 
        "Give it another thought!", "Are you absolutely certain?", 
        "This could be a mistake!", "Have a heart!", "Don't be so cold!", 
        "Change of heart?", "I'm gonna cry...", "You're breaking my heart ;("
    ]

    # Placeholder for the main container
    placeholder = st.empty()

    with placeholder.container():
        # -- SUCCESS STATE --
        if st.session_state.accepted:
            st.markdown("# Yay! I knew you'd say yes! ❤️")
            st.image("https://media.tenor.com/gUiu1zyxfzYAAAAi/bear-kiss-bear-kisses.gif", width=300)
            
            # Reset button (optional)
            if st.button("Reset"):
                st.session_state.accepted = False
                st.session_state.no_count = 0
                st.rerun()

        # -- ASKING STATE --
        else:
            st.markdown("# Will you Forgive me ?")
            st.image("https://media.tenor.com/K3pW1sXm0sAAAAAi/mocha-bear-hearts.gif", width=300)
            
            # Spacer
            st.write("")
            st.write("")

            # Dynamic Columns: As 'No' is clicked, 'Yes' column gets wider
            # Streamlit buttons can't easily change pixel size, so we use columns to shift layout
            col1, col2 = st.columns([1 + (st.session_state.no_count * 0.5), 1])

            with col1:
                # The YES Button
                # We make it primary type so it stands out
                if st.button("YES ❤️", type="primary", use_container_width=True):
                    st.session_state.accepted = True
                    st.rerun()

            with col2:
                # The NO Button
                # Get the phrase based on the count
                idx = min(st.session_state.no_count, len(phrases) - 1)
                button_text = phrases[idx]
                
                if st.button(button_text):
                    st.session_state.no_count += 1
                    st.rerun()

if __name__ == "__main__":
    main()