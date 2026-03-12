import streamlit as st

from agents.claim_agent import extract_claim
from agents.research_agent import research_claim
from agents.factcheck_agent import fact_check


st.title("AI Business Rumor Intelligence Platform")

# session state tracking
if "mode" not in st.session_state:
    st.session_state.mode = "ask"

if "result" not in st.session_state:
    st.session_state.result = None


# -------- ASK MODE --------
if st.session_state.mode == "ask":

    rumor = st.text_input("Enter a rumor or claim")

    if st.button("Analyze"):

        if rumor.strip() == "":
            st.warning("Please enter a rumor")

        else:

            claim = extract_claim(rumor)

            evidence = research_claim(claim)

            analysis = fact_check(claim, evidence)

            st.session_state.result = {
                "rumor": rumor,
                "claim": claim,
                "evidence": evidence,
                "analysis": analysis
            }

            st.session_state.mode = "result"
            st.rerun()


# -------- RESULT MODE --------
elif st.session_state.mode == "result":

    item = st.session_state.result

    st.subheader("Rumor")
    st.write(item["rumor"])

    st.subheader("Extracted Claim")
    st.info(item["claim"])

    st.subheader("Evidence Sources")

    for e in item["evidence"]:
        st.markdown(f"**{e['title']}**")
        st.write(e["url"])
        st.write("---")

    st.subheader("Credibility Analysis")

    result = item["analysis"]
    result_lower = result.lower()

    # color logic
    if "false" in result_lower:
        st.error(result)

    elif "true" in result_lower:
        st.success(result)

    else:
        st.warning(result)

    if st.button("Ask another rumor"):
        st.session_state.mode = "ask"
        st.session_state.result = None
        st.rerun()