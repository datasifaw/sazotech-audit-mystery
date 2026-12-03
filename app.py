
"""
SAZOTECH AuditMystery
Financial Forensics & Interactive Audit Investigation Game

Sprint: 0 - Project Initialization
Issue: AM-3
Subtask: AM-3.4 - UI Rendering Fix
Version: 0.1.0

Jira tracking: Simulated
Git version control: Real
"""

from datetime import datetime

import pandas as pd
import plotly.express as px
import streamlit as st


# ============================================================
# APPLICATION CONFIGURATION
# ============================================================

APP_NAME = "SAZOTECH AuditMystery"
APP_VERSION = "0.1.0"
CURRENT_SPRINT = 0


st.set_page_config(
    page_title=APP_NAME,
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# SESSION STATE
# ============================================================

def initialize_session_state():
    """Initialize the investigation session."""

    defaults = {
        "investigator_name": "Financial Investigator",
        "score": 0,
        "solved_cases": 0,
        "evidence": [],
        "active_case": None,
        "investigation_started": False,
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


initialize_session_state()


# ============================================================
# DEMONSTRATION CASE FILES
# ============================================================

CASE_FILES = [
    {
        "id": "AM-CASE-001",
        "title": "The Missing Money",
        "company": "Nexora Finance",
        "category": "Duplicate Invoices",
        "difficulty": "Beginner",
        "icon": "💰",
        "description": (
            "The finance department suspects duplicate "
            "supplier invoices and repeated payments. "
            "Investigate the financial records."
        ),
        "status": "Planned",
    },
    {
        "id": "AM-CASE-002",
        "title": "The Ghost Supplier",
        "company": "Atlas Consulting",
        "category": "Suspicious Payments",
        "difficulty": "Intermediate",
        "icon": "👻",
        "description": (
            "Several unusual payments have been identified "
            "in the supplier accounts. Determine which "
            "transactions require further investigation."
        ),
        "status": "Planned",
    },
    {
        "id": "AM-CASE-003",
        "title": "The Broken Ledger",
        "company": "Orion Financial Group",
        "category": "Accounting Inconsistencies",
        "difficulty": "Advanced",
        "icon": "📚",
        "description": (
            "The accounting department has reported "
            "inconsistencies between financial records. "
            "Analyze the evidence and identify discrepancies."
        ),
        "status": "Planned",
    },
]


# ============================================================
# NAVIGATION
# ============================================================

PAGES = [
    "🏠 Home",
    "📊 Dashboard",
    "📁 Case Files",
    "🔍 Audit Engine",
    "🧩 Evidence",
    "📄 Reports",
    "ℹ️ About",
]


# ============================================================
# CUSTOM STYLING
# ============================================================

def apply_custom_styles():
    """Apply the AuditMystery visual identity."""

    st.html(
        """
<style>

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

.main-banner {
    padding: 28px;
    margin-bottom: 24px;
    border: 1px solid #334155;
    border-left: 5px solid #38BDF8;
    border-radius: 12px;
    background: linear-gradient(
        135deg,
        #0F172A,
        #1E293B
    );
}

.brand-title {
    color: #F1F5F9;
    font-size: 32px;
    font-weight: 800;
    margin-bottom: 8px;
}

.brand-subtitle {
    color: #38BDF8;
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 2px;
}

.banner-description {
    color: #CBD5E1;
    margin-top: 14px;
    font-size: 15px;
}

</style>
"""
    )


apply_custom_styles()


# ============================================================
# SIDEBAR
# ============================================================

def render_sidebar():
    """Render the main navigation menu."""

    with st.sidebar:

        st.markdown("## 🔎 SAZOTECH")
        st.markdown("### AUDIT MYSTERY")

        st.caption(
            "Financial Forensics & Investigation"
        )

        st.divider()

        st.markdown("#### INVESTIGATOR PROFILE")

        investigator_name = st.text_input(
            "Investigator name",
            value=st.session_state.investigator_name,
            max_chars=50,
            key="investigator_name_input",
        )

        st.session_state.investigator_name = (
            investigator_name.strip()
            or "Financial Investigator"
        )

        st.metric(
            "Investigation score",
            f"{st.session_state.score} XP",
            border=True,
        )

        st.divider()

        page = st.radio(
            "WORKSPACE",
            PAGES,
            key="navigation",
        )

        st.divider()

        st.caption(f"Version: {APP_VERSION}")
        st.caption(f"Sprint: {CURRENT_SPRINT}")
        st.caption("Environment: Development")
        st.caption("Data: Synthetic only")

    return page


# ============================================================
# HEADER
# ============================================================

def render_header():
    """Render the application banner."""

    st.html(
        """
<div class="main-banner">

    <div class="brand-title">
        🔎 SAZOTECH AuditMystery
    </div>

    <div class="brand-subtitle">
        FINANCIAL FORENSICS &amp; INVESTIGATION CENTER
    </div>

    <div class="banner-description">
        Investigate financial records.
        Collect evidence.
        Uncover hidden anomalies.
    </div>

</div>
"""
    )


# ============================================================
# HOME PAGE
# ============================================================

def render_home():
    """Render the investigator welcome page."""

    st.title(
        f"Welcome, {st.session_state.investigator_name}."
    )

    st.write(
        "Your mission is to investigate fictional companies, "
        "identify financial anomalies and prepare "
        "professional audit reports."
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Planned cases",
        len(CASE_FILES),
        border=True,
    )

    col2.metric(
        "Solved cases",
        st.session_state.solved_cases,
        border=True,
    )

    col3.metric(
        "Evidence collected",
        len(st.session_state.evidence),
        border=True,
    )

    col4.metric(
        "Your score",
        f"{st.session_state.score} XP",
        border=True,
    )

    st.divider()

    st.subheader("🎯 Investigation Missions")

    for case in CASE_FILES:

        with st.container(border=True):

            left, right = st.columns([3, 1])

            with left:

                st.markdown(
                    f"### {case['icon']} {case['title']}"
                )

                st.caption(
                    f"{case['id']} | {case['company']}"
                )

                st.write(case["description"])

                st.write(
                    f"**Category:** {case['category']}"
                )

            with right:

                st.write(
                    f"**Level:** {case['difficulty']}"
                )

                st.info(case["status"])

    st.info(
        "Sprint 0: Application initialization. "
        "The investigation engine will be implemented "
        "during the upcoming sprints."
    )


# ============================================================
# DEMONSTRATION DATA
# ============================================================

def get_demo_financial_data():
    """Return fictional financial demonstration records."""

    return pd.DataFrame(
        {
            "Month": [
                "January",
                "February",
                "March",
                "April",
                "May",
                "June",
            ],
            "Payments": [
                125000,
                148000,
                132000,
                176000,
                154000,
                189000,
            ],
            "Transactions": [
                120,
                145,
                132,
                167,
                153,
                184,
            ],
            "Red Flags": [
                2,
                3,
                1,
                5,
                2,
                5,
            ],
        }
    )


# ============================================================
# DASHBOARD PAGE
# ============================================================

def render_dashboard():
    """Render a fictional financial dashboard."""

    st.title("📊 Financial Dashboard")

    st.warning(
        "DEMONSTRATION DATA - These values are fictional "
        "and are not yet connected to the SQLite database."
    )

    financial_data = get_demo_financial_data()

    col1, col2, col3 = st.columns(3)

    total_payments = financial_data["Payments"].sum()
    total_transactions = financial_data["Transactions"].sum()
    total_red_flags = financial_data["Red Flags"].sum()

    col1.metric(
        "Total payments",
        f"€{total_payments:,.0f}",
        border=True,
    )

    col2.metric(
        "Transactions",
        f"{total_transactions:,}",
        border=True,
    )

    col3.metric(
        "Potential red flags",
        int(total_red_flags),
        border=True,
    )

    st.divider()

    chart1, chart2 = st.columns(2)

    with chart1:

        with st.container(border=True):

            st.subheader("Monthly Financial Activity")

            fig_payments = px.bar(
                financial_data,
                x="Month",
                y="Payments",
                color_discrete_sequence=["#38BDF8"],
                template="plotly_dark",
                labels={
                    "Payments": "Payments (€)"
                },
            )

            fig_payments.update_layout(
                paper_bgcolor="#0F172A",
                plot_bgcolor="#1E293B",
                margin=dict(
                    l=20,
                    r=20,
                    t=30,
                    b=20,
                ),
                font_color="#F1F5F9",
            )

            st.plotly_chart(
                fig_payments,
                width="stretch",
            )

    with chart2:

        with st.container(border=True):

            st.subheader("Potential Red Flags")

            fig_flags = px.line(
                financial_data,
                x="Month",
                y="Red Flags",
                markers=True,
                color_discrete_sequence=["#EF4444"],
                template="plotly_dark",
            )

            fig_flags.update_layout(
                paper_bgcolor="#0F172A",
                plot_bgcolor="#1E293B",
                margin=dict(
                    l=20,
                    r=20,
                    t=30,
                    b=20,
                ),
                font_color="#F1F5F9",
            )

            st.plotly_chart(
                fig_flags,
                width="stretch",
            )

    st.subheader("Financial Records - Preview")

    st.dataframe(
        financial_data,
        hide_index=True,
        width="stretch",
    )

    st.caption(
        "Financial anomalies are investigation indicators, "
        "not definitive proof of fraud."
    )


# ============================================================
# CASE FILES PAGE
# ============================================================

def render_case_files():
    """Render the investigation case selection interface."""

    st.title("📁 Investigation Case Files")

    st.write(
        "Explore the planned investigation scenarios."
    )

    case_titles = [
        f"{case['id']} - {case['title']}"
        for case in CASE_FILES
    ]

    selected_case = st.selectbox(
        "Select a case file",
        case_titles,
        key="case_selection",
    )

    case_index = case_titles.index(selected_case)
    case = CASE_FILES[case_index]

    with st.container(border=True):

        st.header(
            f"{case['icon']} {case['title']}"
        )

        col1, col2, col3 = st.columns(3)

        col1.write("**Company**")
        col1.write(case["company"])

        col2.write("**Difficulty**")
        col2.write(case["difficulty"])

        col3.write("**Status**")
        col3.write(case["status"])

        st.divider()

        st.subheader("Investigation Briefing")

        st.write(case["description"])

        st.write(
            f"**Audit category:** {case['category']}"
        )

        if st.button(
            "📂 Open case briefing",
            type="primary",
            key="open_case",
        ):

            st.session_state.active_case = case["id"]
            st.session_state.investigation_started = True

            st.success(
                f"Case briefing opened: {case['id']}"
            )

    if st.session_state.active_case:

        st.info(
            f"Active case: "
            f"{st.session_state.active_case}"
        )

    st.warning(
        "Case selection is functional. "
        "Financial records and investigation rules "
        "will be implemented in Sprints 1 and 2."
    )


# ============================================================
# AUDIT ENGINE PAGE
# ============================================================

def render_audit_engine():
    """Render the planned audit engine interface."""

    st.title("🔍 Financial Audit Engine")

    st.write(
        "This module will contain the financial "
        "anomaly detection rules."
    )

    rules = pd.DataFrame(
        [
            {
                "Issue": "AM-8",
                "Audit Rule": "Duplicate Invoice Detection",
                "Status": "Planned",
            },
            {
                "Issue": "AM-9",
                "Audit Rule": "Suspicious Payment Detection",
                "Status": "Planned",
            },
            {
                "Issue": "AM-10",
                "Audit Rule": "Accounting Consistency Checks",
                "Status": "Planned",
            },
        ]
    )

    st.dataframe(
        rules,
        hide_index=True,
        width="stretch",
    )

    st.info(
        "The audit engine will be developed in Sprint 2 "
        "using Python, SQL and Pandas."
    )


# ============================================================
# EVIDENCE PAGE
# ============================================================

def render_evidence():
    """Render the evidence collection workspace."""

    st.title("🧩 Evidence Collection")

    st.metric(
        "Evidence collected",
        len(st.session_state.evidence),
        border=True,
    )

    if not st.session_state.evidence:

        st.info(
            "No evidence collected yet. "
            "The evidence collection system will be "
            "implemented during Sprint 3."
        )

    else:

        st.dataframe(
            pd.DataFrame(
                st.session_state.evidence
            ),
            width="stretch",
        )


# ============================================================
# REPORTS PAGE
# ============================================================

def render_reports():
    """Render the planned financial reporting workspace."""

    st.title("📄 Financial Audit Reports")

    st.write(
        "This workspace will generate investigation "
        "summaries and financial audit reports."
    )

    st.info(
        "Audit report generation is planned for "
        "Sprint 3 - Issue AM-15."
    )

    st.markdown(
        """
### Planned Report Structure

1. Executive summary
2. Investigation scope
3. Financial records analyzed
4. Potential anomalies
5. Evidence collected
6. Financial impact assessment
7. Recommendations
8. Investigation conclusion
"""
    )


# ============================================================
# ABOUT PAGE
# ============================================================

def render_about():
    """Render application and Scrum information."""

    st.title("ℹ️ About SAZOTECH AuditMystery")

    st.write(
        "An interactive financial audit investigation game "
        "combining financial analysis, software engineering, "
        "data analytics and gamification."
    )

    st.subheader("Project Information")

    st.table(
        pd.DataFrame(
            {
                "Property": [
                    "Application",
                    "Version",
                    "Current Sprint",
                    "Methodology",
                    "Issue Tracking",
                    "Version Control",
                    "Current Issue",
                    "Data Source",
                ],
                "Value": [
                    APP_NAME,
                    APP_VERSION,
                    str(CURRENT_SPRINT),
                    "Agile Scrum",
                    "Jira Simulation",
                    "Git and GitHub",
                    "AM-3",
                    "Synthetic demonstration data",
                ],
            }
        )
    )

    st.subheader("Development Stack")

    st.markdown(
        """
- Python
- SQL and SQLite
- Pandas
- NumPy
- Streamlit
- Plotly
- Faker
- Pytest
- GitHub Actions
- GitHub Desktop
- PowerShell and Git Bash
"""
    )

    st.subheader("Scrum Roadmap")

    roadmap = pd.DataFrame(
        {
            "Sprint": [
                "Sprint 0",
                "Sprint 1",
                "Sprint 2",
                "Sprint 3",
                "Sprint 4",
            ],
            "Objective": [
                "Project Initialization",
                "Financial Database",
                "Audit Engine",
                "Investigation Game",
                "Quality and Release",
            ],
            "Status": [
                "In Progress",
                "To Do",
                "To Do",
                "To Do",
                "To Do",
            ],
        }
    )

    st.dataframe(
        roadmap,
        hide_index=True,
        width="stretch",
    )

    st.warning(
        "Educational and portfolio project only. "
        "This application is not a certified "
        "financial auditing solution."
    )


# ============================================================
# MAIN APPLICATION
# ============================================================

def main():
    """Run the Streamlit application."""

    selected_page = render_sidebar()

    render_header()

    pages = {
        "🏠 Home": render_home,
        "📊 Dashboard": render_dashboard,
        "📁 Case Files": render_case_files,
        "🔍 Audit Engine": render_audit_engine,
        "🧩 Evidence": render_evidence,
        "📄 Reports": render_reports,
        "ℹ️ About": render_about,
    }

    pages[selected_page]()

    st.divider()

    st.caption(
        f"© {datetime.now().year} SAZOTECH | "
        f"AuditMystery v{APP_VERSION} | "
        f"Sprint {CURRENT_SPRINT} | "
        "Synthetic Financial Data"
    )


if __name__ == "__main__":
    main()
