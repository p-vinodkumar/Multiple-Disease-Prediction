import streamlit as st
from PIL import Image
import joblib
import os
from dotenv import load_dotenv

# Try to import optional dependencies
try:
    from code.DiseaseModel import DiseaseModel
    from code.helper import prepare_symptoms_array
    MULTI_DISEASE_AVAILABLE = True
except:
    MULTI_DISEASE_AVAILABLE = False

try:
    import google.generativeai as genai
    CHATBOT_AVAILABLE = True
except:
    CHATBOT_AVAILABLE = False

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="MediPredict AI",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load external CSS
with open('static/styles.css') as f:
    st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# Loading models
@st.cache_resource
def load_models():
    models = {}
    model_files = {
        'diabetes': 'models/diabetes_model.sav',
        'heart': 'models/heart_disease_model.sav',
        'parkinson': 'models/parkinsons_model.sav',
        'lung_cancer': 'models/lung_cancer_model.sav',
        'breast_cancer': 'models/breast_cancer_model.sav',
        'chronic': 'models/chronic_model.sav',
        'hepatitis': 'models/hepititisc_model.sav',
        'liver': 'models/liver_model.sav'
    }
    
    for name, path in model_files.items():
        try:
            if os.path.exists(path):
                models[name] = joblib.load(path)
            else:
                models[name] = None
        except Exception as e:
            models[name] = None
    
    return models

models = load_models()

# Initialize session state
if 'selected_disease' not in st.session_state:
    st.session_state.selected_disease = 'diabetes'

# Sidebar for disease selection
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; padding: 2rem 0;">
        <h1 style="color: #667eea; font-size: 2.5rem; margin-bottom: 0.5rem;">🏥 MediPredict</h1>
        <p style="color: #64748b; font-size: 1rem;">AI-Powered Health Analysis</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 🎯 Select Disease Analysis")
    
    diseases = [
        {'name': 'Multi-Disease', 'icon': '🔍', 'key': 'multi_disease'},
        {'name': 'Diabetes', 'icon': '🩺', 'key': 'diabetes'},
        {'name': 'Heart Disease', 'icon': '❤️', 'key': 'heart'},
        {'name': 'Parkinson\'s', 'icon': '🧠', 'key': 'parkinson'},
        {'name': 'Liver Disease', 'icon': '🫀', 'key': 'liver'},
        {'name': 'Hepatitis', 'icon': '🦠', 'key': 'hepatitis'},
        {'name': 'Lung Cancer', 'icon': '🫁', 'key': 'lung_cancer'},
        {'name': 'Kidney Disease', 'icon': '🫘', 'key': 'chronic'},
        {'name': 'Breast Cancer', 'icon': '🎗️', 'key': 'breast_cancer'}
    ]
    
    for disease in diseases:
        if st.button(f"{disease['icon']} {disease['name']}", key=f"sidebar_{disease['key']}", use_container_width=True):
            st.session_state.selected_disease = disease['key']
            st.rerun()
    
    st.markdown("---")
    st.markdown("**ℹ️ About**")
    st.markdown("Advanced ML models for early disease detection and risk assessment.")
    st.markdown("⚠️ For educational purposes only.")

# Main content area
st.markdown("""
<div class="hero-section">
    <h1 class="hero-title">🏥 MediPredict AI Dashboard</h1>
    <p class="hero-subtitle">Advanced Machine Learning for Early Disease Detection</p>
</div>
""", unsafe_allow_html=True)

disease_key = st.session_state.selected_disease

# Multi-Disease Prediction
if disease_key == 'multi_disease':
        st.markdown('<div class="content-card">', unsafe_allow_html=True)
        
        if MULTI_DISEASE_AVAILABLE:
            try:
                disease_model = DiseaseModel()
                disease_model.load_xgboost('model/xgboost_model.json')
                
                st.markdown("## 🔍 Multi-Disease Prediction")
                st.markdown("Select your symptoms to get an AI-powered disease prediction")
                
                symptoms = st.multiselect(
                    '🩺 What are your symptoms?', 
                    options=disease_model.all_symptoms,
                    help="Select all symptoms you are experiencing"
                )
                
                if st.button('🔮 Predict Disease'):
                    if symptoms:
                        X = prepare_symptoms_array(symptoms)
                        prediction, prob = disease_model.predict(X)
                        
                        st.markdown(f"""
                        <div class="result-success">
                            <h3>🎯 Prediction Result</h3>
                            <h2>{prediction}</h2>
                            <p>Confidence: {prob*100:.2f}%</p>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        tab1, tab2 = st.tabs(["📋 Description", "⚠️ Precautions"])
                        
                        with tab1:
                            st.write(disease_model.describe_predicted_disease())
                        
                        with tab2:
                            precautions = disease_model.predicted_disease_precautions()
                            for i in range(4):
                                st.write(f'✅ {precautions[i]}')
                    else:
                        st.warning("Please select at least one symptom")
            
            except Exception as e:
                st.error("Multi-disease model not available")
        else:
            st.error("🤖 Multi-disease prediction not available. Please check if the required files are present.")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
# Diabetes Prediction
elif disease_key == 'diabetes':
        st.markdown('''
        <div class="disease-info-card">
            <div class="disease-icon">🩺</div>
            <div class="disease-name">Diabetes Risk Assessment</div>
            <div class="disease-desc">Advanced machine learning model to assess diabetes risk based on key health indicators including glucose levels, BMI, and family history.</div>
            <div class="disease-details">Enter your health metrics below for personalized risk assessment</div>
        </div>
        ''', unsafe_allow_html=True)
        
        st.markdown('<div class="content-card">', unsafe_allow_html=True)
        
        try:
            image = Image.open('Photo/d3.jpg')
            st.image(image, caption='Diabetes Prediction Analysis')
        except:
            pass
        
        name = st.text_input("👤 Enter your name:")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            pregnancies = st.number_input("🤰 Number of Pregnancies", min_value=0, max_value=20, value=0)
            skin_thickness = st.number_input("📏 Skin Thickness (mm)", min_value=0.0, max_value=100.0, value=20.0)
            diabetes_pedigree = st.number_input("🧬 Diabetes Pedigree Function", min_value=0.0, max_value=3.0, value=0.5)
        
        with col2:
            glucose = st.number_input("🍯 Glucose Level (mg/dL)", min_value=0, max_value=300, value=120)
            insulin = st.number_input("💉 Insulin Level (μU/mL)", min_value=0, max_value=900, value=80)
        
        with col3:
            blood_pressure = st.number_input("🩸 Blood Pressure (mmHg)", min_value=0, max_value=200, value=80)
            bmi = st.number_input("⚖️ BMI", min_value=0.0, max_value=70.0, value=25.0)
            age = st.number_input("🎂 Age", min_value=1, max_value=120, value=25)
        
        if st.button("🔬 Analyze Diabetes Risk"):
            if models['diabetes'] is None:
                st.error("❌ Diabetes model failed to load. Please check the model file.")
            else:
                try:
                    input_data = [[pregnancies, glucose, blood_pressure, skin_thickness, insulin, bmi, diabetes_pedigree, age]]
                    prediction = models['diabetes'].predict(input_data)
                    
                    if prediction[0] == 1:
                        st.markdown(f"""
                        <div class="result-warning">
                            <h3>⚠️ High Risk Detected</h3>
                            <p>{name}, our analysis indicates a high risk of diabetes. Please consult a healthcare professional.</p>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div class="result-success">
                            <h3>✅ Low Risk</h3>
                            <p>Great news {name}! Your diabetes risk appears to be low. Keep maintaining a healthy lifestyle!</p>
                        </div>
                        """, unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"❌ Prediction error: {str(e)}")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
# Heart Disease Prediction
elif disease_key == 'heart':
        st.markdown('''
        <div class="disease-info-card">
            <div class="disease-icon">❤️</div>
            <div class="disease-name">Heart Disease Risk Assessment</div>
            <div class="disease-desc">Comprehensive cardiovascular risk evaluation using advanced ML algorithms to analyze chest pain patterns, ECG results, and cardiac biomarkers.</div>
            <div class="disease-details">Complete cardiac assessment form below for accurate risk prediction</div>
        </div>
        ''', unsafe_allow_html=True)
        
        st.markdown('<div class="content-card">', unsafe_allow_html=True)
        
        try:
            image = Image.open('Photo/heart2.jpg')
            st.image(image, caption='Heart Health Analysis')
        except:
            pass
        
        name = st.text_input("👤 Enter your name:")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            age = st.number_input("🎂 Age", min_value=1, max_value=120, value=50)
            sex = st.selectbox("👫 Gender", ["Male", "Female"])
            sex_val = 1 if sex == "Male" else 0
            trestbps = st.number_input("🩸 Resting Blood Pressure", min_value=80, max_value=200, value=120)
            thalach = st.number_input("💓 Max Heart Rate", min_value=60, max_value=220, value=150)
        
        with col2:
            cp = st.selectbox("💔 Chest Pain Type", ["Typical Angina", "Atypical Angina", "Non-anginal Pain", "Asymptomatic"])
            cp_val = ["Typical Angina", "Atypical Angina", "Non-anginal Pain", "Asymptomatic"].index(cp)
            chol = st.number_input("🧪 Cholesterol (mg/dL)", min_value=100, max_value=600, value=200)
            oldpeak = st.number_input("📈 ST Depression", min_value=0.0, max_value=10.0, value=1.0)
            ca = st.number_input("🔬 Major Vessels (0-3)", min_value=0, max_value=3, value=0)
        
        with col3:
            restecg = st.selectbox("📊 Resting ECG", ["Normal", "ST-T Wave Abnormality", "Left Ventricular Hypertrophy"])
            restecg_val = ["Normal", "ST-T Wave Abnormality", "Left Ventricular Hypertrophy"].index(restecg)
            slope = st.selectbox("📉 Peak Exercise ST Segment", ["Upsloping", "Flat", "Downsloping"])
            slope_val = ["Upsloping", "Flat", "Downsloping"].index(slope)
            thal = st.selectbox("🩸 Thalassemia", ["Normal", "Fixed Defect", "Reversible Defect"])
            thal_val = ["Normal", "Fixed Defect", "Reversible Defect"].index(thal)
            exang = st.checkbox('💪 Exercise Induced Angina')
            exang_val = 1 if exang else 0
            fbs = st.checkbox('🍯 Fasting Blood Sugar > 120mg/dl')
            fbs_val = 1 if fbs else 0
        
        if st.button("💗 Analyze Heart Health"):
            if models['heart'] is None:
                st.error("❌ Heart disease model failed to load. Please check the model file.")
            else:
                try:
                    input_data = [[age, sex_val, cp_val, trestbps, chol, fbs_val, restecg_val, thalach, exang_val, oldpeak, slope_val, ca, thal_val]]
                    prediction = models['heart'].predict(input_data)
                    
                    if prediction[0] == 1:
                        st.markdown(f"""
                        <div class="result-warning">
                            <h3>⚠️ High Risk Detected</h3>
                            <p>{name}, our analysis indicates a potential risk of heart disease. Please consult a cardiologist immediately.</p>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div class="result-success">
                            <h3>✅ Low Risk</h3>
                            <p>Excellent news {name}! Your heart health appears to be good. Keep up the healthy lifestyle!</p>
                        </div>
                        """, unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"❌ Prediction error: {str(e)}")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
# Parkinson's Prediction
elif disease_key == 'parkinson':
        st.markdown('''
        <div class="disease-info-card">
            <div class="disease-icon">🧠</div>
            <div class="disease-name">Parkinson's Disease Assessment</div>
            <div class="disease-desc">Advanced voice pattern analysis using biomedical voice measurements to detect early signs of Parkinson's disease through speech characteristics.</div>
            <div class="disease-details">Voice analysis parameters for neurological assessment</div>
        </div>
        ''', unsafe_allow_html=True)
        
        st.markdown('<div class="content-card">', unsafe_allow_html=True)
        
        try:
            image = Image.open('Photo/p1.jpg')
            st.image(image, caption='Parkinson\'s Disease Analysis')
        except:
            pass
        
        name = st.text_input("👤 Enter your name:")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            fo = st.number_input("🎵 MDVP:Fo(Hz)", min_value=80.0, max_value=300.0, value=150.0)
            fhi = st.number_input("🎵 MDVP:Fhi(Hz)", min_value=100.0, max_value=600.0, value=200.0)
            flo = st.number_input("🎵 MDVP:Flo(Hz)", min_value=60.0, max_value=250.0, value=100.0)
            jitter_percent = st.number_input("📊 MDVP:Jitter(%)", min_value=0.0, max_value=1.0, value=0.005)
            jitter_abs = st.number_input("📊 MDVP:Jitter(Abs)", min_value=0.0, max_value=0.001, value=0.00003)
            rap = st.number_input("📊 MDVP:RAP", min_value=0.0, max_value=0.1, value=0.003)
            ppq = st.number_input("📊 MDVP:PPQ", min_value=0.0, max_value=0.1, value=0.003)
            ddp = st.number_input("📊 Jitter:DDP", min_value=0.0, max_value=0.3, value=0.009)
        
        with col2:
            shimmer = st.number_input("📊 MDVP:Shimmer", min_value=0.0, max_value=0.2, value=0.03)
            shimmer_db = st.number_input("📊 MDVP:Shimmer(dB)", min_value=0.0, max_value=2.0, value=0.3)
            apq3 = st.number_input("📊 Shimmer:APQ3", min_value=0.0, max_value=0.1, value=0.015)
            apq5 = st.number_input("📊 Shimmer:APQ5", min_value=0.0, max_value=0.1, value=0.017)
            apq = st.number_input("📊 MDVP:APQ", min_value=0.0, max_value=0.2, value=0.024)
            dda = st.number_input("📊 Shimmer:DDA", min_value=0.0, max_value=0.3, value=0.045)
            nhr = st.number_input("📊 NHR", min_value=0.0, max_value=1.0, value=0.025)
            hnr = st.number_input("📊 HNR", min_value=0.0, max_value=40.0, value=20.0)
        
        with col3:
            rpde = st.number_input("📊 RPDE", min_value=0.0, max_value=1.0, value=0.5)
            dfa = st.number_input("📊 DFA", min_value=0.0, max_value=1.0, value=0.7)
            spread1 = st.number_input("📊 spread1", min_value=-10.0, max_value=0.0, value=-5.0)
            spread2 = st.number_input("📊 spread2", min_value=0.0, max_value=1.0, value=0.2)
            d2 = st.number_input("📊 D2", min_value=0.0, max_value=5.0, value=2.0)
            ppe = st.number_input("📊 PPE", min_value=0.0, max_value=1.0, value=0.2)
        
        if st.button("🧠 Analyze Parkinson's Risk"):
            if models['parkinson'] is None:
                st.error("❌ Parkinson's model failed to load. Please check the model file.")
            else:
                try:
                    input_data = [[fo, fhi, flo, jitter_percent, jitter_abs, rap, ppq, ddp, shimmer, shimmer_db, apq3, apq5, apq, dda, nhr, hnr, rpde, dfa, spread1, spread2, d2, ppe]]
                    prediction = models['parkinson'].predict(input_data)
                    
                    if prediction[0] == 1:
                        st.markdown(f"""
                        <div class="result-warning">
                            <h3>⚠️ High Risk Detected</h3>
                            <p>{name}, our analysis indicates potential signs of Parkinson's disease. Please consult a neurologist for further evaluation.</p>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div class="result-success">
                            <h3>✅ Low Risk</h3>
                            <p>Good news {name}! The analysis shows no significant indicators of Parkinson's disease.</p>
                        </div>
                        """, unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"❌ Prediction error: {str(e)}")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
# Liver Disease Prediction
elif disease_key == 'liver':
        st.markdown('''
        <div class="disease-info-card">
            <div class="disease-icon">🫀</div>
            <div class="disease-name">Liver Disease Assessment</div>
            <div class="disease-desc">Hepatic function evaluation using liver enzyme analysis, bilirubin levels, and protein markers to assess liver health and disease risk.</div>
            <div class="disease-details">Complete liver function tests below for comprehensive assessment</div>
        </div>
        ''', unsafe_allow_html=True)
        
        st.markdown('<div class="content-card">', unsafe_allow_html=True)
        
        try:
            image = Image.open('Photo/liver.jpg')
            st.image(image, caption='Liver Health Analysis')
        except:
            pass
        
        name = st.text_input("👤 Enter your name:")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            age = st.number_input("🎂 Age", min_value=1, max_value=120, value=40)
            gender = st.selectbox("👫 Gender", ["Male", "Female"])
            gender_val = 1 if gender == "Male" else 0
            total_bilirubin = st.number_input("🧪 Total Bilirubin", min_value=0.0, max_value=20.0, value=1.0)
            direct_bilirubin = st.number_input("🧪 Direct Bilirubin", min_value=0.0, max_value=10.0, value=0.3)
        
        with col2:
            alkaline_phosphotase = st.number_input("🧪 Alkaline Phosphotase", min_value=0, max_value=2000, value=200)
            alamine_aminotransferase = st.number_input("🧪 Alamine Aminotransferase", min_value=0, max_value=500, value=30)
            aspartate_aminotransferase = st.number_input("🧪 Aspartate Aminotransferase", min_value=0, max_value=500, value=35)
            total_proteins = st.number_input("🧪 Total Proteins", min_value=0.0, max_value=15.0, value=7.0)
        
        with col3:
            albumin = st.number_input("🧪 Albumin", min_value=0.0, max_value=10.0, value=4.0)
            albumin_globulin_ratio = st.number_input("🧪 Albumin/Globulin Ratio", min_value=0.0, max_value=5.0, value=1.2)
        
        if st.button("🫀 Analyze Liver Health"):
            if models['liver'] is None:
                st.error("❌ Liver disease model failed to load. Please check the model file.")
            else:
                try:
                    input_data = [[age, gender_val, total_bilirubin, direct_bilirubin, alkaline_phosphotase, alamine_aminotransferase, aspartate_aminotransferase, total_proteins, albumin, albumin_globulin_ratio]]
                    prediction = models['liver'].predict(input_data)
                    
                    if prediction[0] == 1:
                        st.markdown(f"""
                        <div class="result-warning">
                            <h3>⚠️ High Risk Detected</h3>
                            <p>{name}, our analysis indicates potential liver disease. Please consult a hepatologist for further evaluation.</p>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div class="result-success">
                            <h3>✅ Healthy Liver</h3>
                            <p>Great news {name}! Your liver function appears to be normal. Keep maintaining a healthy lifestyle!</p>
                        </div>
                        """, unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"❌ Prediction error: {str(e)}")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
# Hepatitis Prediction
elif disease_key == 'hepatitis':
        st.markdown('''
        <div class="disease-info-card">
            <div class="disease-icon">🦠</div>
            <div class="disease-name">Hepatitis Risk Assessment</div>
            <div class="disease-desc">Viral hepatitis infection screening using blood marker analysis for hepatitis B and C detection with advanced biomarker patterns.</div>
            <div class="disease-details">Enter blood test results for hepatitis risk evaluation</div>
        </div>
        ''', unsafe_allow_html=True)
        
        st.markdown('<div class="content-card">', unsafe_allow_html=True)
        
        name = st.text_input("👤 Enter your name:")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            age = st.number_input("🎂 Age", min_value=1, max_value=120, value=40)
            sex = st.selectbox("👫 Gender", ["Male", "Female"])
            sex_val = 1 if sex == "Male" else 0
            alb = st.number_input("🧪 ALB", min_value=0.0, max_value=10.0, value=4.0)
            alp = st.number_input("🧪 ALP", min_value=0, max_value=500, value=100)
        
        with col2:
            alt = st.number_input("🧪 ALT", min_value=0, max_value=500, value=30)
            ast = st.number_input("🧪 AST", min_value=0, max_value=500, value=35)
            bil = st.number_input("🧪 BIL", min_value=0.0, max_value=10.0, value=1.0)
            che = st.number_input("🧪 CHE", min_value=0.0, max_value=20.0, value=8.0)
        
        with col3:
            chol = st.number_input("🧪 CHOL", min_value=0.0, max_value=15.0, value=5.0)
            crea = st.number_input("🧪 CREA", min_value=0.0, max_value=5.0, value=1.0)
            ggt = st.number_input("🧪 GGT", min_value=0, max_value=500, value=30)
            prot = st.number_input("🧪 PROT", min_value=0.0, max_value=15.0, value=7.0)
        
        if st.button("🦠 Analyze Hepatitis Risk"):
            if models['hepatitis'] is None:
                st.error("❌ Hepatitis model failed to load. Please check the model file.")
            else:
                try:
                    input_data = [[age, sex_val, alb, alp, alt, ast, bil, che, chol, crea, ggt, prot]]
                    prediction = models['hepatitis'].predict(input_data)
                    
                    if prediction[0] == 1:
                        st.markdown(f"""
                        <div class="result-warning">
                            <h3>⚠️ High Risk Detected</h3>
                            <p>{name}, our analysis indicates potential hepatitis risk. Please consult a healthcare professional immediately.</p>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div class="result-success">
                            <h3>✅ Low Risk</h3>
                            <p>Good news {name}! Your hepatitis risk appears to be low.</p>
                        </div>
                        """, unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"❌ Prediction error: {str(e)}")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
# Lung Cancer Prediction
elif disease_key == 'lung_cancer':
        st.markdown('''
        <div class="disease-info-card">
            <div class="disease-icon">🫁</div>
            <div class="disease-name">Lung Cancer Risk Assessment</div>
            <div class="disease-desc">Respiratory cancer risk evaluation analyzing smoking history, environmental factors, and respiratory symptoms for lung cancer screening.</div>
            <div class="disease-details">Complete lifestyle and symptom assessment for lung cancer risk analysis</div>
        </div>
        ''', unsafe_allow_html=True)
        
        st.markdown('<div class="content-card">', unsafe_allow_html=True)
        
        try:
            image = Image.open('Photo/LC.jpg')
            st.image(image, caption='Lung Cancer Analysis')
        except:
            pass
        
        name = st.text_input("👤 Enter your name:")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            gender = st.selectbox("👫 Gender", ["Male", "Female"])
            gender_val = 1 if gender == "Male" else 0
            age = st.number_input("🎂 Age", min_value=1, max_value=120, value=50)
            smoking = st.selectbox("🚬 Smoking", ["No", "Yes"])
            smoking_val = 1 if smoking == "Yes" else 0
            yellow_fingers = st.selectbox("✋ Yellow Fingers", ["No", "Yes"])
            yellow_fingers_val = 1 if yellow_fingers == "Yes" else 0
            anxiety = st.selectbox("😰 Anxiety", ["No", "Yes"])
            anxiety_val = 1 if anxiety == "Yes" else 0
        
        with col2:
            peer_pressure = st.selectbox("👥 Peer Pressure", ["No", "Yes"])
            peer_pressure_val = 1 if peer_pressure == "Yes" else 0
            chronic_disease = st.selectbox("🏥 Chronic Disease", ["No", "Yes"])
            chronic_disease_val = 1 if chronic_disease == "Yes" else 0
            fatigue = st.selectbox("😴 Fatigue", ["No", "Yes"])
            fatigue_val = 1 if fatigue == "Yes" else 0
            allergy = st.selectbox("🤧 Allergy", ["No", "Yes"])
            allergy_val = 1 if allergy == "Yes" else 0
            wheezing = st.selectbox("🫁 Wheezing", ["No", "Yes"])
            wheezing_val = 1 if wheezing == "Yes" else 0
        
        with col3:
            alcohol_consuming = st.selectbox("🍺 Alcohol Consuming", ["No", "Yes"])
            alcohol_consuming_val = 1 if alcohol_consuming == "Yes" else 0
            coughing = st.selectbox("😷 Coughing", ["No", "Yes"])
            coughing_val = 1 if coughing == "Yes" else 0
            shortness_of_breath = st.selectbox("💨 Shortness of Breath", ["No", "Yes"])
            shortness_of_breath_val = 1 if shortness_of_breath == "Yes" else 0
            swallowing_difficulty = st.selectbox("🤐 Swallowing Difficulty", ["No", "Yes"])
            swallowing_difficulty_val = 1 if swallowing_difficulty == "Yes" else 0
            chest_pain = st.selectbox("💔 Chest Pain", ["No", "Yes"])
            chest_pain_val = 1 if chest_pain == "Yes" else 0
            weight_loss = st.selectbox("⚖️ Weight Loss", ["No", "Yes"])
            weight_loss_val = 1 if weight_loss == "Yes" else 0
        
        if st.button("🫁 Analyze Lung Cancer Risk"):
            if models['lung_cancer'] is None:
                st.error("❌ Lung cancer model failed to load. Please check the model file.")
            else:
                try:
                    input_data = [[gender_val, age, smoking_val, yellow_fingers_val, anxiety_val, peer_pressure_val, chronic_disease_val, fatigue_val, allergy_val, wheezing_val, alcohol_consuming_val, coughing_val, shortness_of_breath_val, swallowing_difficulty_val, chest_pain_val, weight_loss_val]]
                    prediction = models['lung_cancer'].predict(input_data)
                    
                    if prediction[0] == 1:
                        st.markdown(f"""
                        <div class="result-warning">
                            <h3>⚠️ High Risk Detected</h3>
                            <p>{name}, our analysis indicates potential lung cancer risk. Please consult an oncologist immediately.</p>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div class="result-success">
                            <h3>✅ Low Risk</h3>
                            <p>Good news {name}! Your lung cancer risk appears to be low. Keep maintaining a healthy lifestyle!</p>
                        </div>
                        """, unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"❌ Prediction error: {str(e)}")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
# Chronic Kidney Prediction
elif disease_key == 'chronic':
        st.markdown('''
        <div class="disease-info-card">
            <div class="disease-icon">🫘</div>
            <div class="disease-name">Chronic Kidney Disease Assessment</div>
            <div class="disease-desc">Renal function evaluation using creatinine levels, blood pressure, and urinalysis to detect chronic kidney disease progression.</div>
            <div class="disease-details">Complete kidney function tests for comprehensive renal health assessment</div>
        </div>
        ''', unsafe_allow_html=True)
        
        st.markdown('<div class="content-card">', unsafe_allow_html=True)
        
        name = st.text_input("👤 Enter your name:")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            age = st.number_input("🎂 Age", min_value=1, max_value=120, value=50)
            bp = st.number_input("🩸 Blood Pressure", min_value=50, max_value=200, value=120)
            sg = st.number_input("🧪 Specific Gravity", min_value=1.0, max_value=1.1, value=1.02)
            al = st.number_input("🧪 Albumin", min_value=0, max_value=5, value=0)
            su = st.number_input("🍯 Sugar", min_value=0, max_value=5, value=0)
            rbc = st.selectbox("🩸 Red Blood Cells", ["Normal", "Abnormal"])
            rbc_val = 1 if rbc == "Normal" else 0
            pc = st.selectbox("🔬 Pus Cell", ["Normal", "Abnormal"])
            pc_val = 1 if pc == "Normal" else 0
        
        with col2:
            pcc = st.selectbox("🔬 Pus Cell Clumps", ["Present", "Not Present"])
            pcc_val = 1 if pcc == "Present" else 0
            ba = st.selectbox("🦠 Bacteria", ["Present", "Not Present"])
            ba_val = 1 if ba == "Present" else 0
            bgr = st.number_input("🍯 Blood Glucose Random", min_value=50, max_value=500, value=120)
            bu = st.number_input("🧪 Blood Urea", min_value=10, max_value=200, value=40)
            sc = st.number_input("🧪 Serum Creatinine", min_value=0.5, max_value=15.0, value=1.2)
            sod = st.number_input("🧂 Sodium", min_value=100, max_value=200, value=140)
            pot = st.number_input("🥔 Potassium", min_value=2.0, max_value=10.0, value=4.0)
        
        with col3:
            hemo = st.number_input("🩸 Hemoglobin", min_value=5.0, max_value=20.0, value=12.0)
            pcv = st.number_input("📊 Packed Cell Volume", min_value=20, max_value=60, value=40)
            wc = st.number_input("⚪ White Blood Cell Count", min_value=3000, max_value=20000, value=8000)
            rc = st.number_input("🔴 Red Blood Cell Count", min_value=2.0, max_value=8.0, value=4.5)
            htn = st.selectbox("🩸 Hypertension", ["No", "Yes"])
            htn_val = 1 if htn == "Yes" else 0
            dm = st.selectbox("🍯 Diabetes Mellitus", ["No", "Yes"])
            dm_val = 1 if dm == "Yes" else 0
            cad = st.selectbox("❤️ Coronary Artery Disease", ["No", "Yes"])
            cad_val = 1 if cad == "Yes" else 0
        
        if st.button("🫘 Analyze Kidney Health"):
            if models['chronic'] is None:
                st.error("❌ Chronic kidney disease model failed to load. Please check the model file.")
            else:
                try:
                    input_data = [[age, bp, sg, al, su, rbc_val, pc_val, pcc_val, ba_val, bgr, bu, sc, sod, pot, hemo, pcv, wc, rc, htn_val, dm_val, cad_val]]
                    prediction = models['chronic'].predict(input_data)
                    
                    if prediction[0] == 1:
                        st.markdown(f"""
                        <div class="result-warning">
                            <h3>⚠️ High Risk Detected</h3>
                            <p>{name}, our analysis indicates potential chronic kidney disease. Please consult a nephrologist immediately.</p>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div class="result-success">
                            <h3>✅ Healthy Kidneys</h3>
                            <p>Great news {name}! Your kidney function appears to be normal. Keep maintaining a healthy lifestyle!</p>
                        </div>
                        """, unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"❌ Prediction error: {str(e)}")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
# Breast Cancer Prediction
elif disease_key == 'breast_cancer':
        st.markdown('''
        <div class="disease-info-card">
            <div class="disease-icon">🎗️</div>
            <div class="disease-name">Breast Cancer Risk Assessment</div>
            <div class="disease-desc">Mammographic abnormality detection using cell nucleus characteristics analysis from fine needle aspirate for breast cancer diagnosis.</div>
            <div class="disease-details">Enter cell measurement data for breast cancer risk evaluation</div>
        </div>
        ''', unsafe_allow_html=True)
        
        st.markdown('<div class="content-card">', unsafe_allow_html=True)
        
        name = st.text_input("👤 Enter your name:")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            mean_radius = st.number_input("📏 Mean Radius", min_value=5.0, max_value=30.0, value=14.0)
            mean_texture = st.number_input("🔍 Mean Texture", min_value=5.0, max_value=40.0, value=19.0)
            mean_perimeter = st.number_input("📐 Mean Perimeter", min_value=40.0, max_value=200.0, value=92.0)
            mean_area = st.number_input("📊 Mean Area", min_value=100.0, max_value=2500.0, value=655.0)
            mean_smoothness = st.number_input("🌊 Mean Smoothness", min_value=0.05, max_value=0.2, value=0.096)
            mean_compactness = st.number_input("🔲 Mean Compactness", min_value=0.01, max_value=0.35, value=0.104)
            mean_concavity = st.number_input("🌙 Mean Concavity", min_value=0.0, max_value=0.43, value=0.089)
            mean_concave_points = st.number_input("📍 Mean Concave Points", min_value=0.0, max_value=0.2, value=0.048)
            mean_symmetry = st.number_input("⚖️ Mean Symmetry", min_value=0.1, max_value=0.3, value=0.181)
            mean_fractal_dimension = st.number_input("🔢 Mean Fractal Dimension", min_value=0.04, max_value=0.1, value=0.063)
        
        with col2:
            radius_error = st.number_input("📏 Radius Error", min_value=0.1, max_value=3.0, value=0.405)
            texture_error = st.number_input("🔍 Texture Error", min_value=0.3, max_value=5.0, value=1.217)
            perimeter_error = st.number_input("📐 Perimeter Error", min_value=0.7, max_value=22.0, value=2.87)
            area_error = st.number_input("📊 Area Error", min_value=6.0, max_value=542.0, value=40.34)
            smoothness_error = st.number_input("🌊 Smoothness Error", min_value=0.001, max_value=0.03, value=0.007)
            compactness_error = st.number_input("🔲 Compactness Error", min_value=0.002, max_value=0.14, value=0.025)
            concavity_error = st.number_input("🌙 Concavity Error", min_value=0.0, max_value=0.4, value=0.032)
            concave_points_error = st.number_input("📍 Concave Points Error", min_value=0.0, max_value=0.05, value=0.012)
            symmetry_error = st.number_input("⚖️ Symmetry Error", min_value=0.007, max_value=0.08, value=0.02)
            fractal_dimension_error = st.number_input("🔢 Fractal Dimension Error", min_value=0.0008, max_value=0.03, value=0.004)
        
        with col3:
            worst_radius = st.number_input("📏 Worst Radius", min_value=7.0, max_value=36.0, value=16.27)
            worst_texture = st.number_input("🔍 Worst Texture", min_value=12.0, max_value=50.0, value=25.68)
            worst_perimeter = st.number_input("📐 Worst Perimeter", min_value=50.0, max_value=252.0, value=108.0)
            worst_area = st.number_input("📊 Worst Area", min_value=185.0, max_value=4254.0, value=880.0)
            worst_smoothness = st.number_input("🌊 Worst Smoothness", min_value=0.07, max_value=0.22, value=0.132)
            worst_compactness = st.number_input("🔲 Worst Compactness", min_value=0.027, max_value=1.06, value=0.254)
            worst_concavity = st.number_input("🌙 Worst Concavity", min_value=0.0, max_value=1.25, value=0.273)
            worst_concave_points = st.number_input("📍 Worst Concave Points", min_value=0.0, max_value=0.29, value=0.115)
            worst_symmetry = st.number_input("⚖️ Worst Symmetry", min_value=0.16, max_value=0.66, value=0.29)
            worst_fractal_dimension = st.number_input("🔢 Worst Fractal Dimension", min_value=0.055, max_value=0.21, value=0.084)
        
        if st.button("🎗️ Analyze Breast Cancer Risk"):
            if models['breast_cancer'] is None:
                st.error("❌ Breast cancer model failed to load. Please check the model file.")
            else:
                try:
                    input_data = [[mean_radius, mean_texture, mean_perimeter, mean_area, mean_smoothness, mean_compactness, mean_concavity, mean_concave_points, mean_symmetry, mean_fractal_dimension, radius_error, texture_error, perimeter_error, area_error, smoothness_error, compactness_error, concavity_error, concave_points_error, symmetry_error, fractal_dimension_error, worst_radius, worst_texture, worst_perimeter, worst_area, worst_smoothness, worst_compactness, worst_concavity, worst_concave_points, worst_symmetry, worst_fractal_dimension]]
                    prediction = models['breast_cancer'].predict(input_data)
                    
                    if prediction[0] == 1:
                        st.markdown(f"""
                        <div class="result-warning">
                            <h3>⚠️ High Risk Detected</h3>
                            <p>{name}, our analysis indicates potential breast cancer risk. Please consult an oncologist immediately for further evaluation.</p>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div class="result-success">
                            <h3>✅ Low Risk</h3>
                            <p>Good news {name}! Your breast cancer risk appears to be low. Continue regular check-ups and maintain a healthy lifestyle!</p>
                        </div>
                        """, unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"❌ Prediction error: {str(e)}")
        
        st.markdown('</div>', unsafe_allow_html=True)

# Footer in main area
st.markdown("""
<div style="text-align: center; padding: 2rem; margin-top: 3rem; background: rgba(255,255,255,0.1); border-radius: 20px;">
    <p style="color: white; font-size: 1.1rem;">🏥 MediPredict AI | Powered by Machine Learning & AI</p>
    <p style="color: rgba(255,255,255,0.8);">⚠️ This tool is for educational purposes only. Always consult healthcare professionals for medical advice.</p>
</div>
""", unsafe_allow_html=True)