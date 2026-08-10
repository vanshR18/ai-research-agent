import streamlit as st

from pipeline import run_research_pipeline


# PAGE CONFIG

st.set_page_config(
    page_title="Research Lab",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# CSS

st.markdown(
    """
    <style>

    .stApp {
        background-color: #ffffff;
        color: #202124;
    }

    .block-container {
        max-width: 1180px;
        padding-top: 3rem;
        padding-bottom: 4rem;
    }

    #MainMenu {
        visibility: hidden;
    }

    header {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }


    /* ==============================================
       Input
    ============================================== */

    .stTextInput input {
        color: #202124 !important;
        background-color: #ffffff !important;
        -webkit-text-fill-color: #202124 !important;
        caret-color: #202124 !important;

        border: 1px solid #dadce0 !important;
        border-radius: 10px !important;

        height: 52px !important;

        font-size: 16px !important;
    }

    .stTextInput input:focus {
        border-color: #4285f4 !important;

        box-shadow:
            0 0 0 2px rgba(66, 133, 244, 0.10) !important;
    }

    .stTextInput input::placeholder {
        color: #9aa0a6 !important;
        -webkit-text-fill-color: #9aa0a6 !important;
    }


    /* ==============================================
       Start Research Button
    ============================================== */

    .stButton > button {
        background-color: #1a73e8 !important;
        color: #ffffff !important;

        border: 1px solid #1a73e8 !important;
        border-radius: 9px !important;

        font-weight: 500 !important;

        padding: 10px 24px !important;
    }

    .stButton > button:hover {
        background-color: #1765cc !important;
        border-color: #1765cc !important;

        color: #ffffff !important;
    }

    .stButton > button p {
        color: #ffffff !important;
    }


    /* ==============================================
       Download Button
    ============================================== */

    .stDownloadButton > button {
        background-color: #1a73e8 !important;
        color: #ffffff !important;

        border: 1px solid #1a73e8 !important;
        border-radius: 9px !important;

        font-weight: 500 !important;

        padding: 10px 24px !important;
    }

    .stDownloadButton > button:hover {
        background-color: #1765cc !important;
        border-color: #1765cc !important;

        color: #ffffff !important;
    }

    .stDownloadButton > button p {
        color: #ffffff !important;
    }


    /* ==============================================
       Pipeline Cards
    ============================================== */

    .stage-active {
        color: #1a73e8;
    }

    .stage-complete {
        color: #188038;
    }

    .stage-pending {
        color: #9aa0a6;
    }


    </style>
    """,
    unsafe_allow_html=True,
)


# HEADER

st.caption("RESEARCH LAB")

st.title("Research, reason, and write.")

st.write(
    "An autonomous research system that searches the web, "
    "reads relevant sources, synthesizes evidence, "
    "and critically reviews its own work."
)


# INPUT

topic = st.text_input(
    "Research topic",
    placeholder="What would you like to understand?",
)


# PIPELINE DISPLAY

def show_pipeline(active_stage):

    stages = [
        (
            "01",
            "Search",
            "Find reliable and recent information.",
        ),
        (
            "02",
            "Read",
            "Extract deeper information from sources.",
        ),
        (
            "03",
            "Write",
            "Synthesize evidence into a report.",
        ),
        (
            "04",
            "Critique",
            "Review accuracy, clarity, and gaps.",
        ),
    ]

    stage_names = [
        "Search",
        "Read",
        "Write",
        "Critique",
    ]

    if active_stage == "Complete":
        active_index = 4
    else:
        active_index = stage_names.index(active_stage)

    cols = st.columns(4)

    for index, (col, stage) in enumerate(
        zip(cols, stages)
    ):

        number, name, description = stage

        with col:

            # Completed stages
            if index < active_index:

                st.success(
                    f"{number}  {name}"
                )

            # Currently running stage
            elif index == active_index:

                st.info(
                    f"{number}  {name}"
                )

            # Pending stages
            else:

                st.markdown(
                    f"**{number}  {name}**"
                )

            st.caption(description)


# START RESEARCH
if st.button(
    "Start research",
    type="primary",
):

    if not topic.strip():

        st.warning(
            "Please enter a research topic."
        )

    else:

        # RESEARCH PROCESS

        st.subheader("Research process")

        pipeline_placeholder = st.empty()

        status = st.empty()


        # LIVE PIPELINE CALLBACK

        def update_pipeline(stage):

            with pipeline_placeholder.container():

                show_pipeline(stage)

            if stage == "Search":

                status.info(
                    "Searching for reliable and recent sources..."
                )

            elif stage == "Read":

                status.info(
                    "Reading and analyzing relevant sources..."
                )

            elif stage == "Write":

                status.info(
                    "Synthesizing the research into a report..."
                )

            elif stage == "Critique":

                status.info(
                    "Reviewing the report for accuracy and gaps..."
                )

            elif stage == "Complete":

                status.success(
                    "Research complete. "
                    "The report has been reviewed."
                )


        # INITIAL STATE

        update_pipeline("Search")


        try:

            # RUN PIPELINE

            state = run_research_pipeline(
                topic,
                on_stage_change=update_pipeline,
            )


            # OUTPUT

            st.divider()

            st.header("Research output")


            # SEARCH RESULTS

            with st.expander(
                "Search results",
                expanded=False,
            ):

                st.write(
                    state.get(
                        "search_results",
                        "No search results available.",
                    )
                )


            # SOURCE ANALYSIS

            with st.expander(
                "Source analysis",
                expanded=False,
            ):

                st.write(
                    state.get(
                        "scraped_content",
                        "No source analysis available.",
                    )
                )


            # FINAL REPORT

            st.subheader("Final report")

            report = state.get(
                "report",
                "No report generated.",
            )

            st.markdown(report)


            # CRITIC REVIEW

            st.divider()

            st.subheader("Critical review")

            feedback = state.get(
                "feedback",
                "No critic feedback available.",
            )

            st.markdown(feedback)


            # DOWNLOAD

            st.divider()

            st.download_button(
                label="Download report",
                data=str(report),
                file_name="research_report.txt",
                mime="text/plain",
            )


        # ERROR HANDLING

        except Exception as e:

            status.error(
                "The research pipeline encountered an error."
            )

            st.exception(e)