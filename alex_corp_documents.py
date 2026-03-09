

# DOCUMENTS PAGE
elif st.session_state.page == "📁 Documents":
    st.header("📁 Relevant Document Upload")
    st.caption("Upload and manage documents for Alex Corp")

    # Document upload section
    st.markdown("### 📤 Upload Documents")

    uploaded_file = st.file_uploader(
        "Upload documents (PDF, images, text files)",
        type=['pdf', 'png', 'jpg', 'jpeg', 'txt', 'md', 'doc', 'docx'],
        accept_multiple_files=True
    )

    if uploaded_file:
        for file in uploaded_file:
            # Save to uploads folder
            upload_path = Path("/Users/milfred/AlexCorp/Documents/Uploads")
            upload_path.mkdir(parents=True, exist_ok=True)

            file_path = upload_path / file.name
            with open(file_path, "wb") as f:
                f.write(file.getvalue())

            st.success(f"✅ Uploaded: {file.name}")

            # Auto-categorize suggestion
            st.info(f"💡 I'll categorize '{file.name}' and route to appropriate agent")

    # Document categories
    st.markdown("---")
    st.markdown("### 📂 Document Categories")

    doc_tabs = st.tabs(["📄 General", "✈️ Travel", "💼 Business", "🔒 Personal", "🤖 Agent-Specific"])

    with doc_tabs[0]:
        st.markdown("**General Documents**")
        st.markdown("- Uploaded files pending categorization")
        st.markdown("- Notes and memos")
        st.markdown("- Reference materials")

        if st.button("📁 Open General Folder"):
            subprocess.run(["open", "/Users/milfred/AlexCorp/Documents/General"])

    with doc_tabs[1]:
        st.markdown("**Travel Documents**")
        st.markdown("- Passport copies")
        st.markdown("- Flight confirmations")
        st.markdown("- Hotel bookings")
        st.markdown("- Travel insurance")

        if st.button("📁 Open Travel Folder"):
            subprocess.run(["open", "/Users/milfred/AlexCorp/Documents/Travel"])

    with doc_tabs[2]:
        st.markdown("**Business Documents**")
        st.markdown("- Contracts")
        st.markdown("- Invoices")
        st.markdown("- Business cards")
        st.markdown("- Meeting notes")

        if st.button("📁 Open Business Folder"):
            subprocess.run(["open", "/Users/milfred/AlexCorp/Documents/Business"])

    with doc_tabs[3]:
        st.markdown("**Personal Documents**")
        st.markdown("- ID documents")
        st.markdown("- Insurance cards")
        st.markdown("- Medical records")
        st.markdown("- Personal notes")

        if st.button("📁 Open Personal Folder"):
            subprocess.run(["open", "/Users/milfred/AlexCorp/Documents/Personal"])

    with doc_tabs[4]:
        st.markdown("**Agent-Specific Documents**")
        st.markdown("- Trading strategies")
        st.markdown("- Security logs")
        st.markdown("- Content assets")
        st.markdown("- Executive assistant preferences")

        col1, col2 = st.columns(2)
        with col1:
            if st.button("📁 Trading Bot"):
                subprocess.run(["open", "/Users/milfred/AlexCorp/Agents/Trading"])
            if st.button("📁 Security"):
                subprocess.run(["open", "/Users/milfred/AlexCorp/Agents/Security"])
        with col2:
            if st.button("📁 Content Agent"):
                subprocess.run(["open", "/Users/milfred/AlexCorp/Agents/Content"])
            if st.button("📁 Executive Assistant"):
                subprocess.run(["open", "/Users/milfred/AlexCorp/Agents/ExecutiveAssistant"])

    # Instructions
    st.markdown("---")
    st.markdown("### 📝 How to Use")

    st.markdown("""
    **Option 1: Upload via Dashboard (Here)**
    - Drag and drop files above
    - I'll auto-categorize and route to agents
    - Works for any file type

    **Option 2: Upload via Telegram**
    - Send me documents directly in Telegram
    - Tell me: "Save this to [category]"
    - I'll organize and store it

    **Option 3: Manual File Drop**
    - Drop files directly in Mac Mini folders
    - Location: `/Users/milfred/AlexCorp/Documents/`
    - I'll scan and categorize

    **After Upload:**
    - ✅ Files saved locally on Mac Mini
    - 🤖 I route to appropriate agents
    - 📋 Documents indexed for search
    - 🔒 Secure local storage
    """)

    # Recent uploads
    st.markdown("---")
    st.markdown("### 📋 Recent Uploads")

    uploads_path = Path("/Users/milfred/AlexCorp/Documents/Uploads")
    if uploads_path.exists():
        files = sorted(uploads_path.iterdir(), key=lambda x: x.stat().st_mtime, reverse=True)[:10]
        if files:
            for f in files:
                st.text(f"📄 {f.name} - {datetime.fromtimestamp(f.stat().st_mtime).strftime('%Y-%m-%d %H:%M')}")
        else:
            st.info("No uploads yet. Upload your first document above!")
    else:
        st.info("Upload folder ready. Upload your first document!")

    # File paths reference
    st.markdown("---")
    st.markdown("### 📁 File Locations")

    st.code("""
AlexCorp/Documents/
├── Uploads/          # Default upload location
├── General/          # General documents
├── Travel/           # Travel-related
├── Business/         # Business documents
├── Personal/         # Personal/ID documents
└── Agent-Specific/
    ├── Trading/
    ├── Security/
    ├── Content/
    └── ExecutiveAssistant/
    """)
