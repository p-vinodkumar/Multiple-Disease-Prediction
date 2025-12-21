@echo off
echo ========================================
echo   AI Health Predictor Setup
echo ========================================
echo.
echo Installing required packages...
echo.

pip install streamlit
pip install plotly
pip install matplotlib
pip install pandas
pip install streamlit-option-menu
pip install Pillow
pip install numpy
pip install seaborn
pip install joblib
pip install python-dotenv
pip install requests
pip install tqdm
pip install google-generativeai

echo.
echo ========================================
echo   Installation Complete!
echo ========================================
echo.
echo Starting AI Health Predictor...
echo.

streamlit run app_final.py

pause