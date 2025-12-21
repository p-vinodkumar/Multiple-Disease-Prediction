// Disease prediction functionality
let currentDisease = null;

// Show disease selection page
function showSelection() {
    document.getElementById('disease-selection').classList.remove('hidden');
    document.getElementById('diabetes-form').classList.add('hidden');
    document.getElementById('other-forms').classList.add('hidden');
    currentDisease = null;
}

// Show specific disease prediction form
function showPrediction(disease) {
    currentDisease = disease;
    document.getElementById('disease-selection').classList.add('hidden');
    
    if (disease === 'diabetes') {
        document.getElementById('diabetes-form').classList.remove('hidden');
        document.getElementById('other-forms').classList.add('hidden');
    } else {
        document.getElementById('diabetes-form').classList.add('hidden');
        document.getElementById('other-forms').classList.remove('hidden');
    }
}

// Diabetes prediction logic (simplified)
document.getElementById('diabetes-prediction-form').addEventListener('submit', function(e) {
    e.preventDefault();
    
    const formData = new FormData(e.target);
    const name = formData.get('name');
    const pregnancies = parseFloat(formData.get('pregnancies'));
    const glucose = parseFloat(formData.get('glucose'));
    const bloodPressure = parseFloat(formData.get('blood-pressure'));
    const skinThickness = parseFloat(formData.get('skin-thickness'));
    const insulin = parseFloat(formData.get('insulin'));
    const bmi = parseFloat(formData.get('bmi'));
    const diabetesPedigree = parseFloat(formData.get('diabetes-pedigree'));
    const age = parseFloat(formData.get('age'));
    
    // Simplified risk calculation (not actual ML model)
    let riskScore = 0;
    
    // Risk factors
    if (glucose > 140) riskScore += 3;
    else if (glucose > 120) riskScore += 2;
    else if (glucose > 100) riskScore += 1;
    
    if (bmi > 30) riskScore += 2;
    else if (bmi > 25) riskScore += 1;
    
    if (age > 45) riskScore += 2;
    else if (age > 35) riskScore += 1;
    
    if (bloodPressure > 140) riskScore += 2;
    else if (bloodPressure > 120) riskScore += 1;
    
    if (pregnancies > 0) riskScore += 1;
    if (diabetesPedigree > 0.5) riskScore += 1;
    if (insulin > 200) riskScore += 1;
    if (skinThickness > 30) riskScore += 1;
    
    // Determine risk level
    const resultDiv = document.getElementById('diabetes-result');
    let resultHTML = '';
    
    if (riskScore >= 6) {
        resultHTML = `
            <div class="result-warning">
                <h3>⚠️ High Risk Detected</h3>
                <p>${name}, our analysis indicates a high risk of diabetes. Please consult a healthcare professional.</p>
                <p><strong>Risk Score: ${riskScore}/12</strong></p>
            </div>
        `;
    } else if (riskScore >= 3) {
        resultHTML = `
            <div class="result-warning" style="background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);">
                <h3>⚠️ Moderate Risk</h3>
                <p>${name}, our analysis indicates a moderate risk of diabetes. Consider lifestyle changes and consult a healthcare professional.</p>
                <p><strong>Risk Score: ${riskScore}/12</strong></p>
            </div>
        `;
    } else {
        resultHTML = `
            <div class="result-success">
                <h3>✅ Low Risk</h3>
                <p>Great news ${name}! Your diabetes risk appears to be low. Keep maintaining a healthy lifestyle!</p>
                <p><strong>Risk Score: ${riskScore}/12</strong></p>
            </div>
        `;
    }
    
    resultDiv.innerHTML = resultHTML;
    resultDiv.classList.remove('hidden');
    
    // Scroll to result
    resultDiv.scrollIntoView({ behavior: 'smooth' });
});

// Add smooth scrolling for better UX
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        document.querySelector(this.getAttribute('href')).scrollIntoView({
            behavior: 'smooth'
        });
    });
});

// Add loading animation for form submission
function showLoading(button) {
    const originalText = button.innerHTML;
    button.innerHTML = '🔄 Analyzing...';
    button.disabled = true;
    
    setTimeout(() => {
        button.innerHTML = originalText;
        button.disabled = false;
    }, 2000);
}

// Enhanced form validation
function validateForm(formId) {
    const form = document.getElementById(formId);
    const inputs = form.querySelectorAll('input[required]');
    let isValid = true;
    
    inputs.forEach(input => {
        if (!input.value.trim()) {
            input.style.borderColor = '#ef4444';
            isValid = false;
        } else {
            input.style.borderColor = 'rgba(102, 126, 234, 0.2)';
        }
    });
    
    return isValid;
}

// Add input event listeners for real-time validation
document.addEventListener('DOMContentLoaded', function() {
    const inputs = document.querySelectorAll('input');
    inputs.forEach(input => {
        input.addEventListener('input', function() {
            if (this.value.trim()) {
                this.style.borderColor = '#10b981';
            } else {
                this.style.borderColor = 'rgba(102, 126, 234, 0.2)';
            }
        });
    });
});

// Add hover effects for disease cards
document.addEventListener('DOMContentLoaded', function() {
    const cards = document.querySelectorAll('.disease-card');
    cards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-15px) scale(1.02)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0) scale(1)';
        });
    });
});