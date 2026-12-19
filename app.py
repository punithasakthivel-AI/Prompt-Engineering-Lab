
import streamlit as st
import pandas as pd

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Prompt Engineering Lab",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# PROJECT LINKS
# ==========================================

GITHUB_URL = "ADD_YOUR_GITHUB_REPOSITORY_URL_HERE"
LINKEDIN_URL = "https://www.linkedin.com/in/punithasri-sakthivel-025186384/"

# ==========================================
# CUSTOM PROFESSIONAL CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #101827;
    color: #FFFFFF;
}

header[data-testid="stHeader"] {
    background-color: #101827;
}

[data-testid="stSidebar"] {
    background-color: #123D2A;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

h1, h2, h3, h4, h5, p, label,
.stMarkdown, .stCaption {
    color: #FFFFFF !important;
}

div[data-testid="stMetric"] {
    background: #1E293B;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #334155;
}

div[data-testid="stMetricLabel"] {
    color: #CBD5E1 !important;
}

div[data-testid="stMetricValue"] {
    color: #4ADE80 !important;
}

input, textarea {
    background-color: #1E293B !important;
    color: #FFFFFF !important;
    border: 1px solid #4ADE80 !important;
    caret-color: #4ADE80 !important;
}

input::placeholder, textarea::placeholder {
    color: #CBD5E1 !important;
}

div[data-baseweb="select"] > div {
    background-color: #1E293B !important;
    color: #FFFFFF !important;
    border-color: #4ADE80 !important;
}

div[data-baseweb="select"] * {
    color: #FFFFFF !important;
}

.stButton > button {
    background-color: #16A34A !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #15803D !important;
    color: #FFFFFF !important;
}

.stLinkButton > a {
    background-color: #16A34A !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px;
    font-weight: bold;
}

.stLinkButton > a * {
    color: #FFFFFF !important;
}

.metric-card {
    background-color: #1E293B;
    padding: 25px;
    border-radius: 12px;
    border: 1px solid #334155;
    text-align: center;
    min-height: 115px;
}

.metric-value {
    font-size: 32px;
    font-weight: bold;
    color: #4ADE80 !important;
}

.metric-label {
    color: #FFFFFF !important;
    font-size: 14px;
}

.section-card {
    background-color: #1E293B;
    padding: 20px;
    border-radius: 12px;
    border-left: 4px solid #4ADE80;
    min-height: 145px;
}

div[data-testid="stDataFrame"] {
    background-color: #1E293B;
}

hr {
    border-color: #334155;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# TEST INPUTS
# ==========================================

tests = {
    "Summarization": [
        "Artificial Intelligence is transforming education. Students use AI tools to understand difficult concepts, practise questions and receive personalized learning support. Teachers also use AI to organize lessons and evaluate student progress.",

        "Online shopping has become popular because customers can compare products, read reviews and order items from home. Customers should check product quality, delivery details and return policies before purchasing.",

        "Climate change affects weather patterns, agriculture and biodiversity. Reducing pollution, conserving energy and protecting forests are important steps toward a sustainable future.",

        "Database management systems help organizations store, organize and retrieve information. They improve data consistency, security and accessibility.",

        "Regular exercise supports physical fitness and general well-being. Walking, cycling and playing sports are examples of activities that can be included in a healthy routine."
    ],

    "Data Extraction": [
        "Name: Arun Kumar, Age: 25, City: Chennai, Email: arun@example.com",

        "Customer Priya is 30 years old. She lives in Coimbatore and her contact email is priya@example.com.",

        "Order ID 1025. Product Laptop. Quantity 2. Total amount Rs. 85000.",

        "Employee: Ravi. Department: IT. Experience: 3 years. Location: Salem.",

        "Student name Meena, Roll number 21, Course Computer Science, Grade A."
    ],

    "Email Writing": [
        "I need to ask my professor for two extra days to submit my assignment.",

        "Write to customer support because my online order has not arrived yet.",

        "Ask the HR department for an update about my internship application.",

        "Request permission from my manager to attend a technical workshop.",

        "Thank a colleague for helping me complete an important project."
    ]
}

# ==========================================
# PROMPT VERSIONS
# ==========================================

prompts = {

    "Summarization": {

        "V1 - Basic":
        "Summarize the following text in a short paragraph:\n\n{input}",

        "V2 - Improved":
        """You are an expert summarizer.
Read the text carefully.
Identify the main ideas and remove unnecessary details.
Write a clear summary in 3 to 4 sentences.
Do not add information that is not in the source.

Text:
{input}""",

        "V3 - Advanced":
        """Act as a professional content analyst.

Instructions:
1. Identify the central topic.
2. Extract the most important facts.
3. Remove repetition and minor details.
4. Preserve the original meaning.
5. Do not introduce unsupported information.

Output format:
Main Topic:
Key Points:
Final Summary (maximum 4 sentences):

Source Text:
{input}"""
    },

    "Data Extraction": {

        "V1 - Basic":
        "Extract the information from this text:\n\n{input}",

        "V2 - Improved":
        """You are a structured data extraction assistant.
Identify all available fields in the given text.
Return the result as valid JSON.
Use null when a field is missing.
Do not guess missing values.

Input:
{input}""",

        "V3 - Advanced":
        """Act as a professional data extraction system.

Instructions:
1. Read the input carefully.
2. Identify the relevant fields and values.
3. Standardize field names.
4. Preserve original information.
5. Use null for missing values.
6. Never invent information.

Return ONLY valid JSON using this structure:
{
  "name": null,
  "age": null,
  "city": null,
  "email": null,
  "other_details": {}
}

Input Text:
{input}"""
    },

    "Email Writing": {

        "V1 - Basic":
        "Write a polite email about this request:\n\n{input}",

        "V2 - Improved":
        """You are a professional email writing assistant.
Write a polite and clear email based on the request.
Include a subject, greeting, body and closing.
Use a respectful professional tone.

Request:
{input}""",

        "V3 - Advanced":
        """Act as an experienced professional communication assistant.

Requirements:
1. Create a meaningful subject line.
2. Use a respectful greeting.
3. Explain the purpose clearly.
4. Keep the email concise and professional.
5. Include a suitable closing.
6. Do not invent personal details.

Format:
Subject:
Greeting:
Email Body:
Closing:

User Request:
{input}"""
    }
}

# ==========================================
# SESSION STATE
# ==========================================

if "results" not in st.session_state:
    st.session_state.results = []

# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("🤖 PROMPT LAB")
st.sidebar.caption("Generative AI | Prompt Engineering")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Home",
        "Summarization Lab",
        "Data Extraction Lab",
        "Email Writing Lab",
        "Prompt Evaluation",
        "Results & Comparison",
        "About the Project"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("EdVyro | 7-Day Internship")
st.sidebar.caption("Developed by Punithasri")

# ==========================================
# HOME PAGE
# ==========================================

if page == "Home":

    st.title("🤖 Prompt Engineering Lab")

    st.subheader("Design • Test • Evaluate • Improve")

    st.write(
        "An interactive platform to design, test and evaluate "
        "different prompt engineering techniques."
    )

    st.markdown("---")

    c1, c2, c3 = st.columns(3)

    c1.metric("AI Tasks", "03")
    c2.metric("Prompt Versions", "03")
    c3.metric("Planned Test Runs", "45")

    st.markdown("---")

    st.header("Project Overview")

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="section-card">
        <h3>📝 Summarization</h3>
        <p>Convert lengthy text into clear and concise summaries.</p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="section-card">
        <h3>📊 Data Extraction</h3>
        <p>Transform unstructured text into structured JSON.</p>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="section-card">
        <h3>✉️ Email Writing</h3>
        <p>Generate clear and professional emails.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.header("Project Links")

    l1, l2 = st.columns(2)

    with l1:
        if GITHUB_URL.startswith("https://"):
            st.link_button("💻 GitHub Repository", GITHUB_URL)
        else:
            st.info("GitHub link will be added after repository creation.")

    with l2:
        st.link_button("🔗 LinkedIn Profile", LINKEDIN_URL)

    st.markdown("---")

    st.caption(
        "EdVyro Generative AI Internship | Prompt Engineering Lab | 2026"
    )

# ==========================================
# INDIVIDUAL LAB PAGES
# ==========================================

elif page in [
    "Summarization Lab",
    "Data Extraction Lab",
    "Email Writing Lab"
]:

    job = page.replace(" Lab", "")

    st.title("🧪 " + job + " Lab")

    st.write("Test and compare different prompt versions.")

    test_number = st.selectbox(
        "Select Test Input",
        range(1, 6),
        format_func=lambda x: f"Test Case {x}"
    )

    source = tests[job][test_number - 1]

    st.subheader("Test Input")

    st.text_area(
        "Input Text",
        value=source,
        height=120,
        disabled=True,
        key=f"source_{job}_{test_number}"
    )

    version = st.selectbox(
        "Choose Prompt Version",
        list(prompts[job].keys()),
        key=f"version_{job}_{test_number}"
    )

    prompt_text = prompts[job][version].replace(
        "{input}", source
    )

    st.subheader("Generated Prompt")

    st.text_area(
        "Copy this prompt into your AI model",
        value=prompt_text,
        height=250,
        key=f"prompt_{job}_{test_number}_{version}"
    )

    st.info(
        "Run the prompt in an AI model and paste its actual response below."
    )

    output = st.text_area(
        "AI Generated Output",
        height=160,
        placeholder="Paste the actual AI response here...",
        key=f"output_{job}_{test_number}_{version}"
    )

    st.subheader("Output Evaluation")

    s1, s2, s3 = st.columns(3)

    with s1:
        accuracy = st.slider(
            "Accuracy", 1, 5, 3,
            key=f"a_{job}_{test_number}_{version}"
        )

    with s2:
        relevance = st.slider(
            "Relevance", 1, 5, 3,
            key=f"r_{job}_{test_number}_{version}"
        )

    with s3:
        clarity = st.slider(
            "Clarity", 1, 5, 3,
            key=f"c_{job}_{test_number}_{version}"
        )

    reason = st.text_input(
        "Reason for Score",
        placeholder="Explain your evaluation..."
    )

    if st.button(
        "Save Test Result",
        key=f"save_{job}_{test_number}_{version}"
    ):

        if not output.strip():
            st.warning("Please paste an actual AI output.")

        elif not reason.strip():
            st.warning("Please enter the reason for your score.")

        else:

            score = round(
                (accuracy + relevance + clarity) / 3, 2
            )

            result = {
                "Task": job,
                "Test Case": test_number,
                "Version": version,
                "Accuracy": accuracy,
                "Relevance": relevance,
                "Clarity": clarity,
                "Average Score": score,
                "AI Output": output,
                "Reason": reason
            }

            # Prevent duplicate saving of same test/version
            st.session_state.results = [
                r for r in st.session_state.results
                if not (
                    r["Task"] == job
                    and r["Test Case"] == test_number
                    and r["Version"] == version
                )
            ]

            st.session_state.results.append(result)

            st.success(
                f"Result saved successfully! Score: {score}/5"
            )

# ==========================================
# PROMPT EVALUATION
# ==========================================

elif page == "Prompt Evaluation":

    st.title("📋 Prompt Evaluation")

    st.write(
        "Use the same scoring rubric to evaluate all prompt versions."
    )

    rubric = pd.DataFrame({

        "Criteria": [
            "Accuracy",
            "Relevance",
            "Clarity"
        ],

        "Score 1 - Poor": [
            "Incorrect information",
            "Off-topic response",
            "Difficult to understand"
        ],

        "Score 3 - Average": [
            "Partially correct",
            "Partially relevant",
            "Understandable"
        ],

        "Score 5 - Excellent": [
            "Correct and complete",
            "Directly answers the task",
            "Clear and well structured"
        ]
    })

    st.dataframe(
        rubric,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Testing Requirements")

    st.write("""
    - 3 AI tasks.
    - 3 prompt versions per task.
    - 5 test inputs per task.
    - 45 total prompt tests.
    - Evaluate accuracy, relevance and clarity.
    - Compare average scores.
    """)

    st.info(
        "All scores must be based on actual AI-generated outputs."
    )

# ==========================================
# RESULTS AND COMPARISON
# ==========================================

elif page == "Results & Comparison":

    st.title("📊 Results & Comparison")

    if st.session_state.results:

        df = pd.DataFrame(st.session_state.results)

        st.metric(
            "Completed Test Runs",
            len(df)
        )

        st.subheader("Individual Test Results")

        st.dataframe(
            df.drop(columns=["AI Output", "Reason"]),
            use_container_width=True,
            hide_index=True
        )

        summary = df.groupby(
            ["Task", "Version"]
        )["Average Score"].mean().reset_index()

        st.subheader("Prompt Version Comparison")

        st.dataframe(
            summary,
            use_container_width=True,
            hide_index=True
        )

        st.bar_chart(
            summary,
            x="Version",
            y="Average Score",
            color="Task"
        )

        winners = summary.loc[
            summary.groupby("Task")["Average Score"].idxmax()
        ]

        st.subheader("Best Performing Prompt")

        st.dataframe(
            winners,
            use_container_width=True,
            hide_index=True
        )

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Results CSV",
            data=csv,
            file_name="prompt_evaluation_results.csv",
            mime="text/csv"
        )

    else:

        st.info(
            "No results available. Complete your prompt tests first."
        )

# ==========================================
# ABOUT THE PROJECT
# ==========================================

elif page == "About the Project":

    st.title("ℹ️ About the Project")

    st.subheader("Prompt Engineering Lab")

    st.write(
        "A practical Generative AI project focused on "
        "designing, testing and evaluating prompt techniques."
    )

    st.markdown("---")

    st.header("Project Information")

    st.write("**Project Domain:** Generative Artificial Intelligence")

    st.write("**Internship Organization:** EdVyro")

    st.write("**Internship Duration:** 7 Days")

    st.write("**Project Developer:** Punithasri Sakthivel")

    st.markdown("---")

    st.header("Project Objectives")

    st.write("""
    1. Understand effective prompt engineering techniques.
    2. Develop three different prompt versions.
    3. Test prompts using five test inputs.
    4. Evaluate AI responses.
    5. Compare results and identify the best prompt.
    """)

    st.markdown("---")

    st.header("Technologies Used")

    st.write("""
    - Python
    - Streamlit
    - Pandas
    - Generative AI Models
    - Prompt Engineering
    """)

    st.markdown("---")

    st.header("Evaluation Criteria")

    st.write("""
    - Accuracy
    - Relevance
    - Clarity
    """)

    st.markdown("---")

    st.header("Developer")

    st.write("Punithasri Sakthivel")

    st.link_button("LinkedIn Profile", LINKEDIN_URL)

    st.caption(
        "Prompt Engineering Lab | EdVyro Generative AI Internship | 2026"
    )
