import streamlit as st

# 1. Page Configuration
st.set_page_config(page_title="Please Forgive Me?", page_icon="🥺", layout="centered")

# 2. Custom CSS: Pink Theme, Custom Title, Fonts, Hide Header/Footer
st.markdown("""
<style>
/* Background */
.stApp {
    background-color: #ffe4e6;
}

/* Hide Streamlit header & footer */
header {visibility: hidden;}
footer {visibility: hidden;}

/* Import custom font */
@import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@400;600&display=swap');

/* Global text */
html, body, div, h1, p {
    font-family: 'Fredoka', sans-serif;
}

/* Custom Title Style */
.custom-title {
    font-size: 48px;
    font-weight: 600;
    color: #e11d48; /* change title color here */
    text-align: center;
    margin-top: -20px;
}

/* Success Title */
.success-title {
    font-size: 48px;
    font-weight: 600;
    color: #ec4899;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# 3. Session State Management
if 'accepted' not in st.session_state:
    st.session_state.accepted = False
if 'no_count' not in st.session_state:
    st.session_state.no_count = 0

# 4. Main Logic
def main():

    # List of dynamic phrases for "No" button
    phrases = [
        "No", "Are you sure Aishwarya?", "Really sure?", "Think again!",
        "Last chance ha!", "Surely not?", "You might regret this!",
        "Give it another thought!", "Are you absolutely certain?",
        "This could be a mistake!", "I won't watch Stranger Things with you!",
        "Don't be so cold!", "Change of heart?", "I'm gonna cry...",
        "You're breaking my heart ;("
    ]

    # --- SUCCESS STATE ---
    if st.session_state.accepted:
        st.markdown("<div class='success-title'>Yay! I knew you'd forgive me! ❤️</div>", unsafe_allow_html=True)
        st.image("https://media.tenor.com/gUiu1zyxfzYAAAAi/bear-kiss-bear-kisses.gif", width=300)

        if st.button("Reset"):
            st.session_state.accepted = False
            st.session_state.no_count = 0
            st.rerun()

    # --- ASKING STATE ---
    else:
        st.markdown("<div class='custom-title'>Will you Forgive me?</div>", unsafe_allow_html=True)
        st.image("https://media.tenor.com/K3pW1sXm0sAAAAAi/mocha-bear-hearts.gif", width=300)

        # Empty space
        st.write("")
        st.write("")

        # Dynamic column resizing (YES grows as NO is clicked)
        col1, col2 = st.columns([1 + (st.session_state.no_count * 0.5), 1])

        # YES BUTTON
        with col1:
            if st.button("YES ❤️", type="primary", use_container_width=True):
                st.session_state.accepted = True
                st.rerun()

        # NO BUTTON
        with col2:
            idx = min(st.session_state.no_count, len(phrases) - 1)
            button_text = phrases[idx]

            if st.button(button_text):
                st.session_state.no_count += 1
                st.rerun()

# Run App
main()
