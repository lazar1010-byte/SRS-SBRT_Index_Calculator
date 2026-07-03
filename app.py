import streamlit as st

# ---------------------------------------------------
# PAGE SETTINGS
# ---------------------------------------------------

st.set_page_config(
    page_title="SRS/SBRT Index Calculator",
    layout="centered"
)

# ---------------------------------------------------
# TITLE
# ---------------------------------------------------

st.title("SRS/SBRT Index Calculator")

st.markdown("""
Lightweight radiotherapy QA calculator for:

- Conformity Index (CI)
- Paddick Conformity Index
- Homogeneity Index (HI)
- Gradient Index (GI)
""")

st.divider()

# ---------------------------------------------------
# CONFORMITY INDEX
# ---------------------------------------------------

st.header("Conformity Index (CI)")

V_RI = st.number_input(
    "Reference Isodose Volume (V_RI)",
    min_value=0.0,
    format="%.2f"
)

V_PTV = st.number_input(
    "PTV Volume (V_PTV)",
    min_value=0.0,
    format="%.2f"
)

if st.button("Calculate CI"):

    if V_PTV > 0:

        CI = V_RI / V_PTV

        st.success(f"CI = {CI:.2f}")

        if 1.0 <= CI <= 1.2:
            st.info("Excellent conformity")

        elif CI <= 1.5:
            st.warning("Acceptable conformity")

        else:
            st.error("Poor conformity")

    else:
        st.error("PTV volume must be greater than 0")

st.divider()

# ---------------------------------------------------
# PADDICK CONFORMITY INDEX
# ---------------------------------------------------

st.header("Paddick Conformity Index")

TV_PIV = st.number_input(
    "TV covered by Prescription Isodose (TV_PIV)",
    min_value=0.0,
    format="%.2f"
)

TV = st.number_input(
    "Target Volume (TV)",
    min_value=0.0,
    format="%.2f"
)

PIV = st.number_input(
    "Prescription Isodose Volume (PIV)",
    min_value=0.0,
    format="%.2f"
)

if st.button("Calculate Paddick CI"):

    if TV > 0 and PIV > 0:

        paddick = (TV_PIV ** 2) / (TV * PIV)

        st.success(f"Paddick CI = {paddick:.2f}")

        if 0.7 <= paddick <= 1.0:
            st.info("Excellent conformity")

        else:
            st.warning("Outside optimal range")

    else:
        st.error("TV and PIV must be greater than 0")

st.divider()

# ---------------------------------------------------
# HOMOGENEITY INDEX
# ---------------------------------------------------

st.header("Homogeneity Index (HI)")

D2 = st.number_input(
    "D2%",
    min_value=0.0,
    format="%.2f"
)

D98 = st.number_input(
    "D98%",
    min_value=0.0,
    format="%.2f"
)

if st.button("Calculate HI"):

    if D98 > 0:

        HI = D2 / D98

        st.success(f"HI = {HI:.2f}")

        if 1.0 <= HI <= 1.3:
            st.info("Good homogeneity")

        else:
            st.warning("High heterogeneity")

    else:
        st.error("D98 must be greater than 0")

st.divider()

# ---------------------------------------------------
# GRADIENT INDEX
# ---------------------------------------------------

st.header("Gradient Index (GI)")

V50 = st.number_input(
    "V50%",
    min_value=0.0,
    format="%.2f"
)

V100 = st.number_input(
    "V100%",
    min_value=0.0,
    format="%.2f"
)

if st.button("Calculate GI"):

    if V100 > 0:

        GI = V50 / V100

        st.success(f"GI = {GI:.2f}")

        if GI < 3:
            st.info("Excellent gradient")

        elif 3 <= GI <= 5:
            st.success("Very good gradient")

        elif GI <= 6:
            st.warning("Acceptable gradient")

        else:
            st.error("Poor gradient")

    else:
        st.error("V100 must be greater than 0")

st.divider()

# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------

st.caption("Created for SRS/SBRT radiotherapy plan evaluation")
