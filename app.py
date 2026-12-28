
import streamlit as st

from services.business_service import analyze_business
from services.recommendation_service import generate_recommendations
from services.roadmap_service import generate_roadmap

from utils.roadmap_validator import (
    validate_roadmap,
    validate_roadmap_recommendations,
    validate_task_statuses
)


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Digital Business Advisor",
    page_icon="💜",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #f5f3ff 0%, #eff6ff 100%);
}

[data-testid="stHeader"] {
    background: transparent;
}

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* Main heading */

.hero {
    background: linear-gradient(120deg, #6d28d9, #2563eb);
    padding: 35px;
    border-radius: 22px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 8px 25px rgba(79, 70, 229, 0.18);
}

.hero h1 {
    color: white;
    font-size: 34px;
    margin-bottom: 10px;
}

.hero p {
    color: #ede9fe;
    font-size: 16px;
}

/* Section headings */

.section-title {
    color: #4c1d95;
    font-size: 23px;
    font-weight: 700;
    margin-top: 20px;
}

/* Information cards */

.info-card {
    background: white;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #e9d5ff;
    box-shadow: 0 4px 14px rgba(0,0,0,0.04);
    margin-bottom: 15px;
    min-height: 145px;
}

.info-card h3 {
    color: #6d28d9;
    font-size: 19px;
}

.info-card p {
    color: #475569;
    font-size: 14px;
}

/* Metrics */

[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 15px;
    border: 1px solid #ddd6fe;
}

/* Buttons */

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(100deg, #7c3aed, #2563eb);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px 20px;
    font-weight: 600;
    transition: 0.3s;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: linear-gradient(100deg, #5b21b6, #1d4ed8);
    color: white;
    transform: translateY(-2px);
}

/* Input fields */

.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 10px;
}

/* Expanders */

[data-testid="stExpander"] {
    background: white;
    border: 1px solid #ddd6fe;
    border-radius: 13px;
}

/* ==========================================
   SIDEBAR VISIBILITY FIX
   ========================================== */

[data-testid="stSidebar"] {
    background: #ede9fe !important;
}

/* Make sidebar text dark and readable */

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] h4,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #292044 !important;
}

/* Navigation radio labels */

[data-testid="stSidebar"] [role="radiogroup"] label {
    background: transparent !important;
    border-radius: 10px;
    padding: 8px 10px;
    color: #292044 !important;
    font-weight: 600 !important;
}

/* Navigation text */

[data-testid="stSidebar"] [role="radiogroup"] label p,
[data-testid="stSidebar"] [role="radiogroup"] label span {
    color: #292044 !important;
    font-weight: 600 !important;
}

/* Navigation hover effect */

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: #dcd2ff !important;
    color: #6d28d9 !important;
}

/* Sidebar headings */

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #4c1d95 !important;
    font-weight: 700;
}

/* Sidebar caption */

[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    color: #51436f !important;
}

/* Sidebar information messages */

[data-testid="stSidebar"] [data-testid="stAlert"] p {
    color: #292044 !important;
}

/* Sidebar divider */

[data-testid="stSidebar"] hr {
    border-color: #c4b5fd !important;
}

/* Footer */

.footer {
    text-align: center;
    color: #64748b;
    padding: 25px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SESSION STATE
# ==========================================

if "results" not in st.session_state:
    st.session_state.results = None

if "page" not in st.session_state:
    st.session_state.page = "Home"

if "sample_data" not in st.session_state:
    st.session_state.sample_data = False


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown("# 💜 Digital Advisor")

    st.caption("Smart solutions for small businesses")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Home",
            "Business Profile",
            "Business Analysis",
            "Recommendations",
            "Digital Roadmap"
        ],
        key="page"
    )

    st.divider()

    st.markdown("### ✨ About")

    st.write(
        "An AI-powered platform that helps small businesses "
        "understand their digital needs and discover practical "
        "transformation opportunities."
    )

    st.divider()

    if st.session_state.results:
        st.success("Report generated")

    else:
        st.info("Complete your business profile to begin.")


# ==========================================
# HOME PAGE
# ==========================================

if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>💜 Digital Business Advisor</h1>
        <p>AI-Powered Small Business Digital Transformation Platform</p>
        <p>
        Discover smarter ways to manage your business,
        improve digital practices and plan your transformation.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">What would you like to explore?</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="info-card">
            <h3>📊 Business Analysis</h3>
            <p>
            Understand your current digital practices,
            identify challenges and assess your
            indicative digital maturity.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="info-card">
            <h3>🗺️ Digital Roadmap</h3>
            <p>
            Follow a structured three-phase transformation
            plan with practical implementation tasks.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="info-card">
            <h3>💡 Smart Recommendations</h3>
            <p>
            Explore affordable digital solutions
            based on your business challenges.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="info-card">
            <h3>🚀 Digital Opportunities</h3>
            <p>
            Discover ways to improve customer management,
            inventory, orders and marketing.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("🏪 Businesses We Support")

    business_col1, business_col2, business_col3 = st.columns(3)

    with business_col1:

        st.markdown("### 👗 Boutique")
        st.caption("Customer orders and inventory")

        st.markdown("### 🥐 Bakery")
        st.caption("Stock and order management")

    with business_col2:

        st.markdown("### 💇 Salon")
        st.caption("Customer and appointment records")

        st.markdown("### 🍽️ Restaurant")
        st.caption("Orders and inventory")

    with business_col3:

        st.markdown("### 🛍️ Retail Shop")
        st.caption("Product and stock management")

        st.markdown("### 🏢 Other Businesses")
        st.caption("Business-specific digital solutions")

    st.divider()

    st.info(
        "👈 Select Business Profile from the sidebar "
        "to start your digital transformation assessment."
    )


# ==========================================
# BUSINESS PROFILE PAGE
# ==========================================

elif page == "Business Profile":

    st.markdown("""
    <div class="hero">
        <h1>🏢 Business Profile</h1>
        <p>Tell us about your business and its current digital practices.</p>
    </div>
    """, unsafe_allow_html=True)

    st.progress(
        0.25,
        text="Step 1 of 3: Business Information"
    )

    # Load sample business

    if st.button("✨ Load Sample Business - Priya Boutique"):

        st.session_state.sample_data = True
        st.rerun()

    sample = st.session_state.sample_data

    with st.form("business_form"):

        st.subheader("📝 Basic Information")

        col1, col2 = st.columns(2)

        with col1:

            business_name = st.text_input(
                "Business Name",
                value="Priya Boutique" if sample else "",
                placeholder="Enter your business name"
            )

            business_type = st.selectbox(
                "Business Category",
                [
                    "Boutique",
                    "Bakery",
                    "Salon",
                    "Restaurant",
                    "Retail Shop",
                    "Other"
                ]
            )

        with col2:

            employees = st.number_input(
                "Number of Employees",
                min_value=1,
                max_value=10000,
                value=3 if sample else 1
            )

        st.divider()

        st.subheader("💻 Current Digital Practices")

        customer_management = st.text_area(
            "👥 Customer Management",
            value=(
                "Customer names, phone numbers, measurements "
                "and order details are recorded manually in notebooks."
                if sample else ""
            ),
            placeholder="How do you maintain customer information?"
        )

        marketing_method = st.text_area(
            "📢 Marketing Method",
            value=(
                "WhatsApp messages, customer referrals and "
                "occasional Instagram posts."
                if sample else ""
            ),
            placeholder="How do you promote your business?"
        )

        inventory_management = st.text_area(
            "📦 Inventory Management",
            value=(
                "Available fabrics and finished products are "
                "tracked manually in notebooks. Stock updates "
                "are sometimes missed."
                if sample else ""
            ),
            placeholder="How do you track products and stock?"
        )

        digital_tools = st.text_area(
            "🖥️ Digital Tools Currently Used",
            value="WhatsApp and Excel" if sample else "",
            placeholder="Example: WhatsApp, Excel, Instagram"
        )

        main_challenge = st.text_area(
            "⚠️ Main Business Challenge",
            value=(
                "Difficulty tracking customer orders, "
                "inventory and pending deliveries."
                if sample else ""
            ),
            placeholder="What is your biggest business problem?"
        )

        st.divider()

        submitted = st.form_submit_button(
            "🚀 Analyse My Business",
            use_container_width=True
        )

    # ==========================================
    # FORM SUBMISSION
    # ==========================================

    if submitted:

        required_fields = {
            "Business Name": business_name,
            "Customer Management": customer_management,
            "Marketing Method": marketing_method,
            "Inventory Management": inventory_management,
            "Digital Tools": digital_tools,
            "Main Challenge": main_challenge
        }

        empty_fields = [
            field
            for field, value in required_fields.items()
            if not value.strip()
        ]

        if empty_fields:

            st.error(
                "Please complete: " + ", ".join(empty_fields)
            )

        else:

            business_data = {
                "business_name": business_name.strip(),
                "business_type": business_type,
                "employees": str(employees),
                "customer_management": customer_management.strip(),
                "marketing_method": marketing_method.strip(),
                "inventory_management": inventory_management.strip(),
                "digital_tools": digital_tools.strip(),
                "main_challenge": main_challenge.strip()
            }

            try:

                progress = st.progress(
                    0,
                    text="Preparing your business analysis..."
                )

                with st.spinner("🤖 AI is analysing your business..."):

                    # STEP 1: BUSINESS ANALYSIS

                    progress.progress(
                        15,
                        text="Analysing business practices..."
                    )

                    analysis = analyze_business(business_data)

                    # STEP 2: RECOMMENDATIONS

                    progress.progress(
                        45,
                        text="Generating digital recommendations..."
                    )

                    recommendations = generate_recommendations(
                        business_data,
                        analysis
                    )

                    # STEP 3: DIGITAL ROADMAP

                    progress.progress(
                        75,
                        text="Creating your digital roadmap..."
                    )

                    roadmap = generate_roadmap(
                        business_data,
                        analysis,
                        recommendations
                    )

                    # STEP 4: VALIDATION

                    progress.progress(
                        90,
                        text="Validating your roadmap..."
                    )

                    warnings = []

                    warnings.extend(
                        validate_roadmap(roadmap)
                    )

                    warnings.extend(
                        validate_roadmap_recommendations(
                            roadmap,
                            recommendations
                        )
                    )

                    warnings.extend(
                        validate_task_statuses(roadmap)
                    )

                    # STORE RESULTS

                    st.session_state.results = {
                        "business_data": business_data,
                        "analysis": analysis,
                        "recommendations": recommendations,
                        "roadmap": roadmap,
                        "warnings": warnings
                    }

                    progress.progress(
                        100,
                        text="Your report is ready!"
                    )

                # Clear sample mode after successful generation

                st.session_state.sample_data = False

                st.success(
                    "🎉 Business analysis completed!"
                )

                st.info(
                    "Go to Business Analysis, Recommendations "
                    "or Digital Roadmap from the sidebar."
                )

            # ==========================================
            # ERROR HANDLING
            # ==========================================

            except Exception as error:

                error_message = str(error).lower()

                if (
                    "429" in error_message
                    or "rate_limit" in error_message
                ):

                    st.warning(
                        "Groq API rate limit reached. "
                        "Please wait before generating another report."
                    )

                elif (
                    "401" in error_message
                    or "authentication" in error_message
                ):

                    st.error(
                        "API authentication failed. "
                        "Please check your Groq configuration."
                    )

                elif "timeout" in error_message:

                    st.error(
                        "The AI request timed out. Please try again."
                    )

                else:

                    st.error(
                        "Unable to generate your report. "
                        "Please check the technical details."
                    )

                with st.expander("Technical error details"):

                    st.code(str(error))


# ==========================================
# DISPLAY GENERATED RESULTS
# ==========================================

elif page in [
    "Business Analysis",
    "Recommendations",
    "Digital Roadmap"
]:

    if not st.session_state.results:

        st.warning(
            "Please complete your Business Profile first "
            "to generate your report."
        )

        if st.button("Go to Business Profile"):

            st.session_state.page = "Business Profile"
            st.rerun()

    else:

        results = st.session_state.results

        analysis = results["analysis"]

        recommendations = results["recommendations"]

        roadmap = results["roadmap"]


        # ==========================================
        # BUSINESS ANALYSIS
        # ==========================================

        if page == "Business Analysis":

            st.markdown("""
            <div class="hero">
                <h1>📊 Business Analysis</h1>
                <p>Understand your business's current digital position.</p>
            </div>
            """, unsafe_allow_html=True)

            st.subheader("Business Overview")

            st.write(analysis.business_summary)

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Digital Maturity",
                    analysis.digital_maturity_level
                )

            with col2:

                st.metric(
                    "Identified Problems",
                    len(analysis.identified_problems)
                )

            with col3:

                st.metric(
                    "Improvement Areas",
                    len(analysis.improvement_areas)
                )

            st.caption(
                "Maturity is an indicative AI assessment, "
                "not a certified audit."
            )

            st.divider()

            left, right = st.columns(2)

            with left:

                st.subheader("🔴 Identified Problems")

                for problem in analysis.identified_problems:

                    st.error(problem)

            with right:

                st.subheader("🟢 Improvement Areas")

                for area in analysis.improvement_areas:

                    st.success(area)

            st.divider()

            st.subheader("💡 Recommended Actions")

            for index, action in enumerate(
                analysis.recommended_actions,
                1
            ):

                st.markdown(f"**{index}.** {action}")


        # ==========================================
        # RECOMMENDATIONS
        # ==========================================

        elif page == "Recommendations":

            st.markdown("""
            <div class="hero">
                <h1>💡 Smart Recommendations</h1>
                <p>Explore digital solutions for your business challenges.</p>
            </div>
            """, unsafe_allow_html=True)

            st.write(
                f"Total Recommendations: "
                f"{len(recommendations.recommendations)}"
            )

            for index, rec in enumerate(
                recommendations.recommendations,
                1
            ):

                with st.expander(
                    f"✨ {index}. {rec.recommendation_title}",
                    expanded=True
                ):

                    st.markdown("**Problem Addressed**")

                    st.write(rec.problem_addressed)

                    st.markdown("**Suggested Solution**")

                    st.write(rec.suggested_solution)

                    st.markdown("**Why This Is Useful**")

                    st.write(rec.reason)

                    st.markdown("**Implementation Steps**")

                    for step_index, step in enumerate(
                        rec.implementation_steps,
                        1
                    ):

                        st.checkbox(
                            step,
                            key=f"rec_{index}_step_{step_index}"
                        )

                    st.divider()

                    status = rec.implementation_status

                    if status == "Ready to implement":

                        st.success(f"🟢 {status}")

                    elif status == "Requires configuration":

                        st.info(f"🔵 {status}")

                    else:

                        st.warning(f"🟠 {status}")

                    st.write(
                        "**Verification Required:** "
                        + (
                            "Yes"
                            if rec.verification_required
                            else "No"
                        )
                    )

                    st.caption(rec.verification_note)

            st.divider()

            st.subheader("🌟 Potential Business Benefits")

            for benefit in recommendations.expected_benefits:

                st.success(benefit)

            st.caption(
                "These are potential benefits, not guaranteed results."
            )


        # ==========================================
        # DIGITAL ROADMAP
        # ==========================================

        elif page == "Digital Roadmap":

            st.markdown("""
            <div class="hero">
                <h1>🗺️ Digital Transformation Roadmap</h1>
                <p>Your step-by-step journey towards better digital practices.</p>
            </div>
            """, unsafe_allow_html=True)

            st.write(roadmap.roadmap_summary)

            st.divider()

            for index, phase in enumerate(roadmap.phases, 1):

                st.markdown(
                    f'<div class="section-title">'
                    f'🚀 Phase {index}: {phase.phase_name}'
                    f'</div>',
                    unsafe_allow_html=True
                )

                st.subheader("Objectives")

                for objective in phase.objectives:

                    st.markdown(f"- {objective}")

                st.subheader("Implementation Tasks")

                for task_index, task in enumerate(
                    phase.tasks,
                    1
                ):

                    with st.container(border=True):

                        st.markdown(
                            f"**Task {task_index}: "
                            f"{task.task_description}**"
                        )

                        st.caption(
                            "Source Recommendation: "
                            + task.source_recommendation
                        )

                        if task.implementation_status == "Ready to implement":

                            st.success(
                                task.implementation_status
                            )

                        elif task.implementation_status == "Requires configuration":

                            st.info(
                                task.implementation_status
                            )

                        else:

                            st.warning(
                                task.implementation_status
                            )

                        st.write(
                            "**Verification Required:** "
                            + (
                                "Yes"
                                if task.verification_required
                                else "No"
                            )
                        )

                        st.caption(task.verification_note)

                st.subheader("Expected Outcomes")

                for outcome in phase.expected_outcomes:

                    st.markdown(f"✨ {outcome}")

                st.divider()

            # ROADMAP VALIDATION

            with st.expander("🔍 Roadmap Validation"):

                if results["warnings"]:

                    st.warning(
                        "Some items require manual review."
                    )

                    for warning in results["warnings"]:

                        st.markdown(f"- {warning}")

                else:

                    st.success(
                        "No issues detected by the current validation checks."
                    )


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    💜 Digital Business Advisor |
    AI-Powered Small Business Digital Transformation

    <br><br>

    Built with Python, LangChain, Groq and Streamlit.
</div>
""", unsafe_allow_html=True)
