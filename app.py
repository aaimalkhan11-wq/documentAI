import streamlit as st
import pandas as pd

# --------------------------------
# Page Configuration
# --------------------------------
st.set_page_config(
    page_title="Document AI",
    page_icon="📄",
    layout="wide"
)

# --------------------------------
# Sidebar
# --------------------------------
st.sidebar.title("📄 Document AI")

page = st.sidebar.radio(
    "Navigation",
    ["Home", "Contact Us"]
)

# =================================
# HOME PAGE
# =================================
if page == "Home":

    st.title("📄 Document AI Platform")

    st.write(
        "Upload your document below to start processing."
    )

    st.divider()

    # Upload document
    uploaded_file = st.file_uploader(
        "📤 Upload Your Document",
        type=["pdf", "docx", "txt", "csv"]
    )

    if uploaded_file is not None:

        st.success("✅ Document uploaded successfully!")

        # --------------------------------
        # File Information
        # --------------------------------
        st.subheader("📋 Document Information")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.write("**File Name**")
            st.write(uploaded_file.name)

        with col2:
            st.write("**File Type**")
            st.write(uploaded_file.type)

        with col3:
            st.write("**File Size**")
            st.write(
                f"{uploaded_file.size / 1024:.2f} KB"
            )

        st.divider()

        # --------------------------------
        # TXT File
        # --------------------------------
        if uploaded_file.name.endswith(".txt"):

            text = uploaded_file.read().decode("utf-8")

            st.subheader("📖 Document Content")

            st.text_area(
                "Text Preview",
                text,
                height=300
            )

        # --------------------------------
        # CSV File
        # --------------------------------
        elif uploaded_file.name.endswith(".csv"):

            df = pd.read_csv(uploaded_file)

            st.subheader("📊 Dataset Preview")

            st.dataframe(
                df,
                use_container_width=True
            )

        # --------------------------------
        # PDF / DOCX
        # --------------------------------
        else:

            st.info(
                "📄 Your document is ready for processing."
            )

            if st.button("🚀 Process Document"):

                st.success(
                    "Document processing started!"
                )


# =================================
# CONTACT US PAGE
# =================================
elif page == "Contact Us":

    st.title("📞 Contact Us")

    st.write(
        "Have a question? Send us a message."
    )

    st.divider()

    with st.form("contact_form"):

        name = st.text_input(
            "Your Name"
        )

        email = st.text_input(
            "Email Address"
        )

        subject = st.text_input(
            "Subject"
        )

        message = st.text_area(
            "Your Message",
            height=150
        )

        submitted = st.form_submit_button(
            "📨 Send Message"
        )

        if submitted:

            if name and email and message:

                st.success(
                    "✅ Your message has been submitted!"
                )

            else:

                st.warning(
                    "⚠️ Please fill in all required fields."
                )

    st.divider()

    st.subheader("📍 Our Information")

    st.write("📧 Email: support@example.com")
    st.write("📱 Phone: +92 300 1234567")
    st.write("🌐 Website: www.example.com")


    