import streamlit as st
import numpy as np
import joblib

# Load model
model = joblib.load("models/model.pkl")

# ---------------------------
# PAGE CONFIG
# ---------------------------
st.set_page_config(
    page_title="Student Performance AI System",
    page_icon="🎓",
    layout="centered"
)

# ---------------------------
# HEADER
# ---------------------------
st.title("🎓 Student Performance Prediction System")
st.markdown("### AI-powered risk prediction for student academic performance")

st.markdown("---")

# ---------------------------
# INPUT FORM (REALISTIC UI)
# ---------------------------
st.subheader("📊 Student Information")

col1, col2 = st.columns(2)

with col1:
    attendance = st.slider("Attendance (%)", 0, 100, 75)
    quiz_avg = st.slider("Quiz Average", 0, 100, 60)
    study_hours = st.slider("Study Hours per Week", 0, 20, 5)

with col2:
    assign_avg = st.slider("Assignment Average", 0, 100, 65)
    midterm = st.slider("Midterm Score", 0, 100, 60)

st.markdown("---")

# ---------------------------
# PREDICTION BUTTON
# ---------------------------
if st.button("🔍 Predict Performance"):

    input_data = np.array([[attendance, quiz_avg, assign_avg, study_hours, midterm]])
    prediction = model.predict(input_data)[0]
    prob = model.predict_proba(input_data)[0][1]

    # ---------------------------
    # RESULT UI
    # ---------------------------
    st.subheader("📈 Prediction Result")

    col3, col4 = st.columns(2)

    with col3:
        st.metric("Risk Probability", f"{prob*100:.2f}%")

    with col4:
        if prediction == 1:
            st.success("✅ Student is LIKELY TO PASS")
        else:
            st.error("⚠️ Student is AT RISK")

    # ---------------------------
    # RISK BAR (VISUAL)
    # ---------------------------
    st.markdown("### Risk Level")

    st.progress(float(prob))

    if prob < 0.3:
        st.info("Low Risk - Student is performing well")
    elif prob < 0.7:
        st.warning("Medium Risk - Needs attention")
    else:
        st.error("High Risk - Immediate intervention required")

    # ---------------------------
    # INTERVENTION SUGGESTIONS
    # ---------------------------
    st.markdown("### 🎯 Recommended Actions")

    if prob > 0.7:
        st.write("- Assign mentor")
        st.write("- Increase study monitoring")
        st.write("- Weekly performance tracking")
    elif prob > 0.4:
        st.write("- Provide extra practice materials")
        st.write("- Encourage attendance improvement")
    else:
        st.write("- Continue current learning plan")
        st.write("- Encourage peer learning")

# ---------------------------
# FOOTER
# ---------------------------
st.markdown("---")
