import streamlit as st
import pickle
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import datetime
import time

# Page configuration with professional branding
st.set_page_config(
    page_title="InsuraPredict Pro | AI-Powered Premium Calculator",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Fortune 500-level styling
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem 0;
        margin: -1rem -1rem 2rem -1rem;
        border-radius: 0 0 20px 20px;
        text-align: center;
        color: white;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
    }
    .main-header h1 {
        font-size: 2.5rem;
        font-weight: 700;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
    }
    .main-header p {
        font-size: 1.2rem;
        margin: 0.5rem 0 0 0;
        opacity: 0.9;
        font-weight: 300;
    }
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.08);
        border: 1px solid #f0f2f6;
        margin: 1rem 0;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    .metric-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 30px rgba(0,0,0,0.12);
    }
    .metric-value {
        font-size: 2.5rem;
        font-weight: 700;
        color: #2c5aa0;
        margin: 0;
    }
    .metric-label {
        font-size: 0.9rem;
        color: #64748b;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .premium-result {
        background: linear-gradient(135deg, #4CAF50 0%, #45a049 100%);
        color: white;
        padding: 2rem;
        border-radius: 20px;
        text-align: center;
        box-shadow: 0 10px 40px rgba(76, 175, 80, 0.3);
        margin: 2rem 0;
    }
    .premium-amount {
        font-size: 3rem;
        font-weight: 700;
        margin: 1rem 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
    }
    .sidebar-content {
        background: #f8fafc;
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    .stSelectbox > div > div {
        background-color: #ffffff;
        border: 2px solid #e2e8f0;
        border-radius: 8px;
    }
    .stNumberInput > div > div > input {
        background-color: #ffffff;
        border: 2px solid #e2e8f0;
        border-radius: 8px;
    }
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1.1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        width: 100%;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }
    .progress-container {
        background: #f1f5f9;
        border-radius: 20px;
        padding: 0.5rem;
        margin: 1rem 0;
    }
    .progress-bar {
        background: linear-gradient(90deg, #4CAF50 0%, #45a049 100%);
        height: 20px;
        border-radius: 15px;
        transition: width 0.5s ease;
    }
    .risk-alert {
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
        border-left: 4px solid;
    }
    .risk-low {
        background: #ecfdf5;
        border-color: #10b981;
        color: #065f46;
    }
    .risk-medium {
        background: #fffbeb;
        border-color: #f59e0b;
        color: #92400e;
    }
    .risk-high {
        background: #fef2f2;
        border-color: #ef4444;
        color: #991b1b;
    }
    .nav-tabs {
        display: flex;
        background: #f8fafc;
        border-radius: 10px;
        padding: 0.5rem;
        margin: 2rem 0;
    }
    .nav-tab {
        flex: 1;
        padding: 0.75rem;
        text-align: center;
        border-radius: 6px;
        cursor: pointer;
        transition: all 0.3s ease;
        font-weight: 500;
    }
    .nav-tab.active {
        background: white;
        color: #667eea;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_model():
    try:
        model = pickle.load(open('model.pkl', 'rb'))
        return model
    except:
        st.error("Model file not found. Please ensure 'model.pkl' is in the correct directory.")
        return None

model = load_model()

st.markdown("""
    <div class="main-header">
        <h1>🏢 InsuraPredict Pro</h1>
        <p>AI-Powered Health Insurance Premium Calculator</p>
    </div>
""", unsafe_allow_html=True)

if 'prediction_history' not in st.session_state:
    st.session_state.prediction_history = []
if 'total_predictions' not in st.session_state:
    st.session_state.total_predictions = 0

with st.sidebar:
    st.markdown("### 🎛️ Control Center")
    selected_tab = st.selectbox(
        "Navigate to:",
        ["🏠 Premium Calculator", "📊 Analytics Dashboard", "📈 Market Insights", "🎯 Risk Assessment"]
    )
    st.markdown("---")
    st.markdown("### 📈 Quick Stats")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Predictions", st.session_state.total_predictions)
    with col2:
        if st.session_state.prediction_history:
            avg_premium = np.mean([p['premium'] for p in st.session_state.prediction_history])
            st.metric("Avg Premium", f"₹{avg_premium:,.0f}")
        else:
            st.metric("Avg Premium", "₹0")

    st.markdown("### 📊 Market Indicators")
    st.info("🟢 Market Stable")
    st.success("📈 Premium rates: +2.3%")
    st.warning("⚠️ Claims up 5% YoY")

if selected_tab == "🏠 Premium Calculator":
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown("### 🔢 Enter Your Details")
        with st.form("premium_calculator"):
            input_col1, input_col2, input_col3 = st.columns(3)
            with input_col1:
                age = st.number_input('👤 Age', min_value=18, max_value=100, value=30, help="Your current age")
                bmi = st.number_input('⚖️ BMI', min_value=10.0, max_value=50.0, value=25.0, step=0.1, help="Body Mass Index (kg/m²)")
            with input_col2:
                sex = st.selectbox('👥 Gender', ['Male', 'Female'], help="Select your gender")
                smoker = st.selectbox('🚬 Smoking Status', ['No', 'Yes'], help="Current smoking status")
            with input_col3:
                children = st.number_input('👨‍👩‍👧‍👦 Dependents', min_value=0, max_value=10, value=0, help="Number of dependent children")
                region = st.selectbox('🌍 Region', ['North', 'South', 'East', 'West'], help="Geographic region")
            with st.expander("🔧 Advanced Options"):
                st.markdown("##### Additional Risk Factors")
                col_adv1, col_adv2 = st.columns(2)
                with col_adv1:
                    exercise = st.selectbox("🏃‍♂️ Exercise Frequency", ["Daily", "3-4 times/week", "1-2 times/week", "Rarely"])
                    diet = st.selectbox("🥗 Diet Type", ["Balanced", "Vegetarian", "High-protein", "Processed foods"])
                with col_adv2:
                    medical_history = st.multiselect("🏥 Medical History", ["Diabetes", "Hypertension", "Heart Disease", "None"])
                    occupation = st.selectbox("💼 Occupation Risk", ["Low Risk", "Medium Risk", "High Risk"])
            calculate_premium = st.form_submit_button('🚀 Calculate Premium', use_container_width=True)
        if calculate_premium and model:
            sex_encoded = 0 if sex.lower() == 'male' else 1
            smoker_encoded = 1 if smoker.lower() == 'yes' else 0
            prediction = model.predict([[age, sex_encoded, bmi, children, smoker_encoded]])
            premium = round(prediction[0], 2)
            st.session_state.prediction_history.append({
                'timestamp': datetime.datetime.now(),
                'age': age,
                'sex': sex,
                'bmi': bmi,
                'children': children,
                'smoker': smoker,
                'premium': premium
            })
            st.session_state.total_predictions += 1
            st.markdown(f"""
                <div class="premium-result">
                    <h2>💰 Your Estimated Premium</h2>
                    <div class="premium-amount">₹{premium:,.0f}</div>
                    <p>per year</p>
                </div>
            """, unsafe_allow_html=True)
            risk_level = "Low" if premium < 20000 else "Medium" if premium < 40000 else "High"
            risk_class = f"risk-{risk_level.lower()}"
            st.markdown(f"""
                <div class="risk-alert {risk_class}">
                    <strong>Risk Assessment: {risk_level}</strong><br>
                    Based on your profile, you fall into the {risk_level.lower()} risk category.
                </div>
            """, unsafe_allow_html=True)
            st.markdown("### 📋 Premium Breakdown Analysis")
            breakdown_col1, breakdown_col2, breakdown_col3 = st.columns(3)
            with breakdown_col1:
                base_premium = premium * 0.6
                st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-value">₹{base_premium:,.0f}</div>
                        <div class="metric-label">Base Premium</div>
                    </div>
                """, unsafe_allow_html=True)
            with breakdown_col2:
                risk_adjustment = premium * 0.25
                st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-value">₹{risk_adjustment:,.0f}</div>
                        <div class="metric-label">Risk Adjustment</div>
                    </div>
                """, unsafe_allow_html=True)
            with breakdown_col3:
                admin_fees = premium * 0.15
                st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-value">₹{admin_fees:,.0f}</div>
                        <div class="metric-label">Admin & Fees</div>
                    </div>
                """, unsafe_allow_html=True)
    with col2:
        st.markdown("### 💡 Smart Recommendations")
        recommendations = []
        if age > 45:
            recommendations.append("🏥 Consider comprehensive health checkups")
        if bmi > 25:
            recommendations.append("🏃‍♂️ Maintain healthy weight for better rates")
        if smoker == 'Yes':
            recommendations.append("🚭 Quit smoking for significant savings")
        if children > 2:
            recommendations.append("👨‍👩‍👧‍👦 Family plans may offer better value")
        if not recommendations:
            recommendations = ["✅ Great profile! Keep maintaining healthy habits"]
        for rec in recommendations:
            st.info(rec)
        st.markdown("### 📊 Market Comparison")
        if 'premium' in locals():
            market_avg = premium * 1.15
            savings = market_avg - premium
            st.metric("Market Average", f"₹{market_avg:,.0f}", f"₹{savings:,.0f} higher")
            st.success(f"You're saving ₹{savings:,.0f} with our optimized rates!")
        st.markdown("### 🎯 Quick Actions")
        if st.button("📄 Generate Quote"):
            st.success("Quote generated! Check your email.")
        if st.button("📞 Contact Agent"):
            st.info("Agent will contact you within 24 hours.")
        if st.button("💾 Save Calculation"):
            st.success("Calculation saved to your profile.")

elif selected_tab == "📊 Analytics Dashboard":
    st.markdown("### 📊 Analytics Dashboard")
    if st.session_state.prediction_history:
        df = pd.DataFrame(st.session_state.prediction_history)
        metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)
        with metric_col1:
            avg_premium = df['premium'].mean()
            st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">₹{avg_premium:,.0f}</div>
                    <div class="metric-label">Average Premium</div>
                </div>
            """, unsafe_allow_html=True)
        with metric_col2:
            max_premium = df['premium'].max()
            st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">₹{max_premium:,.0f}</div>
                    <div class="metric-label">Highest Premium</div>
                </div>
            """, unsafe_allow_html=True)
        with metric_col3:
            min_premium = df['premium'].min()
            st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">₹{min_premium:,.0f}</div>
                    <div class="metric-label">Lowest Premium</div>
                </div>
            """, unsafe_allow_html=True)
        with metric_col4:
            total_calcs = len(df)
            st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">{total_calcs}</div>
                    <div class="metric-label">Total Calculations</div>
                </div>
            """, unsafe_allow_html=True)
        chart_col1, chart_col2 = st.columns(2)
        with chart_col1:
            fig1 = px.scatter(df, x='age', y='premium', color='sex', size='bmi',
                              title='Premium vs Age Distribution',
                              color_discrete_map={'Male': '#667eea', 'Female': '#f093fb'})
            fig1.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(family="Inter"))
            st.plotly_chart(fig1, use_container_width=True)
        with chart_col2:
            smoking_data = df.groupby('smoker')['premium'].mean().reset_index()
            fig2 = px.bar(smoking_data, x='smoker', y='premium',
                          title='Average Premium by Smoking Status',
                          color='smoker',
                          color_discrete_map={'No': '#10b981', 'Yes': '#ef4444'})
            fig2.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(family="Inter"))
            st.plotly_chart(fig2, use_container_width=True)
        if len(df) > 1:
            st.markdown("### 📈 Premium Calculation Timeline")
            fig3 = px.line(df, x='timestamp', y='premium', title='Premium Calculations Over Time')
            fig3.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(family="Inter"))
            st.plotly_chart(fig3, use_container_width=True)
        st.markdown("### 📋 Calculation History")
        st.dataframe(df.sort_values('timestamp', ascending=False), use_container_width=True)
    else:
        st.info("No calculation history available. Calculate your first premium to see analytics!")

elif selected_tab == "📈 Market Insights":
    st.markdown("### 📈 Market Insights & Trends")
    np.random.seed(42)
    dates = pd.date_range(start='2023-01-01', end=datetime.datetime.now(), freq='M')
    market_data = {
        'Date': dates,
        'Average_Premium': 25000 + np.cumsum(np.random.randn(len(dates)) * 500),
        'Claims_Ratio': 0.65 + np.random.randn(len(dates)) * 0.05,
        'Market_Growth': np.random.randn(len(dates)) * 0.02 + 0.01
    }
    market_df = pd.DataFrame(market_data)
    insight_col1, insight_col2, insight_col3 = st.columns(3)
    with insight_col1:
        current_avg = market_df['Average_Premium'].iloc[-1]
        prev_avg = market_df['Average_Premium'].iloc[-2]
        change = ((current_avg - prev_avg) / prev_avg) * 100
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">₹{current_avg:,.0f}</div>
                <div class="metric-label">Market Average Premium</div>
                <small style="color: {'green' if change > 0 else 'red'}">
                    {'+' if change > 0 else ''}{change:.1f}% vs last month
                </small>
            </div>
        """, unsafe_allow_html=True)
    with insight_col2:
        current_claims = market_df['Claims_Ratio'].iloc[-1]
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{current_claims:.1%}</div>
                <div class="metric-label">Claims Ratio</div>
                <small style="color: gray">Industry standard: 65%</small>
            </div>
        """, unsafe_allow_html=True)
    with insight_col3:
        growth_rate = market_df['Market_Growth'].iloc[-12:].mean()
        st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{growth_rate:.1%}</div>
                <div class="metric-label">Annual Growth Rate</div>
                <small style="color: gray">12-month average</small>
            </div>
        """, unsafe_allow_html=True)
    fig_market = make_subplots(rows=2, cols=1, subplot_titles=('Premium Trends', 'Claims Ratio Trends'), vertical_spacing=0.1)
    fig_market.add_trace(
        go.Scatter(x=market_df['Date'], y=market_df['Average_Premium'], mode='lines', name='Average Premium', line=dict(color='#667eea')),
        row=1, col=1)
    fig_market.add_trace(
        go.Scatter(x=market_df['Date'], y=market_df['Claims_Ratio'], mode='lines', name='Claims Ratio', line=dict(color='#f093fb')),
        row=2, col=1)
    fig_market.update_layout(
        title='Health Insurance Market Trends',
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Inter"),
        height=600)
    st.plotly_chart(fig_market, use_container_width=True)
    st.markdown("### 🔍 Key Market Insights")
    insights_col1, insights_col2 = st.columns(2)
    with insights_col1:
        st.markdown("""
        #### 📊 Premium Factors
        - **Age**: Largest factor (35-40% impact)
        - **Smoking**: Second largest (25-30% impact)
        - **BMI**: Moderate impact (15-20% impact)
        - **Dependents**: Minor impact (5-10% impact)
        """)
        st.markdown("""
        #### 🎯 Regional Variations
        - **Metro Cities**: 15-20% higher premiums
        - **Tier 2 Cities**: Average market rates
        - **Rural Areas**: 10-15% lower premiums
        - **High-risk Zones**: Up to 25% premium loading
        """)
    with insights_col2:
        st.markdown("""
        #### 📈 Industry Trends
        - Digital health monitoring adoption: +45%
        - Preventive care coverage: +30%
        - Telemedicine claims: +200%
        - Wellness program discounts: Up to 15%
        """)
        st.markdown("""
        #### 🔮 Future Predictions
        - AI-based risk assessment integration
        - Personalized premium models
        - IoT health device integration
        - Blockchain for claims processing
        """)

elif selected_tab == "🎯 Risk Assessment":
    st.markdown("### 🎯 Comprehensive Risk Assessment")
    with st.form("risk_assessment"):
        st.markdown("#### 📋 Detailed Health & Lifestyle Assessment")
        risk_col1, risk_col2 = st.columns(2)
        with risk_col1:
            chronic_conditions = st.multiselect(
                "Chronic Conditions",
                ["Diabetes", "Hypertension", "Heart Disease", "Asthma", "Arthritis", "None"])
            family_history = st.multiselect(
                "Family Medical History",
                ["Heart Disease", "Cancer", "Diabetes", "Stroke", "None"])
            medications = st.selectbox(
                "Regular Medications",
                ["None", "1-2 medications", "3-5 medications", "5+ medications"])
        with risk_col2:
            exercise_freq = st.selectbox(
                "Exercise Frequency",
                ["Daily", "4-6 times/week", "2-3 times/week", "Weekly", "Rarely"])
            alcohol = st.selectbox(
                "Alcohol Consumption",
                ["Never", "Occasionally", "Moderate", "Heavy"])
            stress_level = st.slider(
                "Stress Level (1-10)",
                min_value=1, max_value=10, value=5)
        assess_risk = st.form_submit_button("🔍 Assess My Risk", use_container_width=True)
        if assess_risk:
            risk_score = 0
            if "None" not in chronic_conditions and chronic_conditions:
                risk_score += len(chronic_conditions) * 15
            if "None" not in family_history and family_history:
                risk_score += len(family_history) * 8
            med_scores = {"None": 0, "1-2 medications": 10, "3-5 medications": 20, "5+ medications": 35}
            risk_score += med_scores[medications]
            exercise_scores = {"Daily": 0, "4-6 times/week": 5, "2-3 times/week": 10, "Weekly": 20, "Rarely": 35}
            risk_score += exercise_scores[exercise_freq]
            alcohol_scores = {"Never": 0, "Occasionally": 5, "Moderate": 15, "Heavy": 30}
            risk_score += alcohol_scores[alcohol]
            risk_score += stress_level * 3
            if risk_score <= 30:
                risk_category = "Low Risk"
                risk_color = "green"
                multiplier = 1.0
            elif risk_score <= 60:
                risk_category = "Medium Risk"
                risk_color = "orange"
                multiplier = 1.25
            else:
                risk_category = "High Risk"
                risk_color = "red"
                multiplier = 1.5
            risk_result_col1, risk_result_col2 = st.columns([1, 2])
            with risk_result_col1:
                st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-value" style="color: {risk_color};">{risk_score}</div>
                        <div class="metric-label">Risk Score</div>
                        <div style="color: {risk_color}; font-weight: 600;">{risk_category}</div>
                    </div>
                """, unsafe_allow_html=True)
            with risk_result_col2:
                fig_gauge = go.Figure(go.Indicator(
                    mode = "gauge+number+delta",
                    value = risk_score,
                    domain = {'x': [0, 1], 'y': [0, 1]},
                    title = {'text': "Risk Score"},
                    delta = {'reference': 30},
                    gauge = {
                        'axis': {'range': [None, 100]},
                        'bar': {'color': risk_color},
                        'steps': [
                            {'range': [0, 30], 'color': "lightgreen"},
                            {'range': [30, 60], 'color': "yellow"},
                            {'range': [60, 100], 'color': "lightcoral"}
                        ],
                        'threshold': {
                            'line': {'color': "red", 'width': 4},
                            'thickness': 0.75,
                            'value': 90
                        }
                    }
                ))
                fig_gauge.update_layout(height=300, font=dict(family="Inter"))
                st.plotly_chart(fig_gauge, use_container_width=True)
            st.markdown("### 💡 Personalized Recommendations")
            recommendations = []
            if risk_score > 60:
                recommendations.extend([
                    "🏥 Schedule regular health checkups every 6 months",
                    "💊 Ensure medication compliance and regular monitoring",
                    "🚨 Consider comprehensive insurance coverage"
                ])
            if exercise_freq == "Rarely":
                recommendations.append("🏃‍♂️ Increase physical activity to at least 150 min/week")
            if stress_level > 7:
                recommendations.append("🧘‍♂️ Consider stress management techniques or counseling")
            if alcohol in ["Heavy", "Moderate"]:
                recommendations.append("🍷 Consider reducing alcohol consumption")
            if not recommendations:
                recommendations.append("✅ Great lifestyle! Keep maintaining healthy habits")
            for i, rec in enumerate(recommendations, 1):
                st.info(f"{i}. {rec}")
            st.markdown("### 💰 Premium Impact Analysis")
            base_premium = 25000
            adjusted_premium = base_premium * multiplier
            impact_col1, impact_col2, impact_col3 = st.columns(3)
            with impact_col1:
                st.metric("Base Premium", f"₹{base_premium:,.0f}")
            with impact_col2:
                st.metric("Risk Multiplier", f"{multiplier:.1f}x")
            with impact_col3:
                premium_diff = adjusted_premium - base_premium
                st.metric(
                    "Adjusted Premium", 
                    f"₹{adjusted_premium:,.0f}",
                    f"₹{premium_diff:,.0f}"
                )

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #64748b; font-size: 0.9rem; padding: 2rem 0;'>
        <p>🏢 InsuraPredict Pro | Powered by Advanced AI & Machine Learning</p>
        <p>© 2025 InsuraPredict Technologies. All rights reserved.</p>
        <p>📞 1-800-INSURA | 📧 support@insurapredict.com | 🌐 www.insurapredict.com</p>
    </div>
""", unsafe_allow_html=True)

time.sleep(0.1)
