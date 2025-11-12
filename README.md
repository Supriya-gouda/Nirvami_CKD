# 🧠 Nirvami - Chronic Kidney Disease Detection Web Application

An AI-powered web application built with Flask and Machine Learning that provides early screening for Chronic Kidney Disease (CKD) based on simple health parameters.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.1.2-green.svg)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.7.2-orange.svg)
![License](https://img.shields.io/badge/License-Educational-yellow.svg)

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Screenshots](#screenshots)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Input Parameters](#input-parameters)
- [Technology Stack](#technology-stack)
- [Disclaimer](#disclaimer)

## 🎯 Overview

**Nirvami** leverages artificial intelligence and machine learning to analyze simple health parameters and predict the risk of Chronic Kidney Disease. The application provides:

- Quick CKD risk assessment based on 8 medical parameters
- User-friendly web interface with modern design
- Instant predictions with confidence scores
- Educational tool for understanding CKD risk factors

## ✨ Features

- 🧠 **AI-Powered Predictions** - Trained machine learning model for CKD risk assessment
- 🎨 **Modern UI** - Clean, responsive design with kidney-themed background
- ⚡ **Instant Results** - Real-time predictions with probability scores
- 📊 **Simple Input** - Easy-to-use form with 8 key health parameters
- 🔒 **Privacy-Focused** - All processing done locally, no data stored
- 📱 **Responsive Design** - Works on desktop, tablet, and mobile devices

## 📸 Screenshots

### Home Page
![Home Page](image1.png)
*Landing page with kidney background and clear call-to-action*

### Prediction Form
![Prediction Form](image2.png)
*Simple input form for entering health parameters*

### Results Page
![Results Page](image3.png)
*Detailed prediction results with confidence score and recommendations*

## 📁 Project Structure

```
CKD_webapp/
├── app.py                  # Flask application entrypoint
├── CKD.pkl                 # Trained ML model (pickle format)
├── requirements.txt        # Python dependencies
├── start.ps1              # PowerShell convenience script
├── .gitignore             # Git ignore rules
├── README.md              # This file
├── image1.png             # Screenshot - Home page
├── image2.png             # Screenshot - Prediction form
├── image3.png             # Screenshot - Results page
└── templates/
    ├── home.html          # Landing page template
    ├── indexnew.html      # Prediction form template
    └── result.html        # Results page template
```

## 🚀 Installation

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

### Quick Setup (Windows PowerShell)

1. **Clone or download this repository**

2. **Navigate to the project directory**
```powershell
cd "path\to\CKD_webapp"
```

3. **Install required dependencies**
```powershell
pip install -r requirements.txt
```

### Dependencies

The application requires the following Python packages:

- Flask >= 3.1.2
- pandas >= 2.3.3
- numpy >= 2.2.6
- scikit-learn >= 1.7.2

All dependencies are listed in `requirements.txt` for easy installation.

## 💻 Usage

### Option 1: Using the Convenience Script

set the $projectPath with your folder location in start.ps1

```powershell
.\start.ps1
```

This script will automatically:
- Check for/create a virtual environment
- Install dependencies
- Start the Flask application

### Option 2: Manual Start

```powershell
python app.py
```

### Access the Application

Once running, open your web browser and navigate to:
```
http://127.0.0.1:5000
```

### Stopping the Application

Press `CTRL+C` in the terminal to stop the Flask server.

## 📊 Input Parameters

The model analyzes **8 medical parameters** to predict CKD risk:

| Parameter | Type | Description | Normal Range/Values |
|-----------|------|-------------|---------------------|
| **Red Blood Cells** | Binary | Presence of RBC in urine | 1 = Normal, 0 = Abnormal |
| **Pus Cell** | Binary | Presence of pus cells | 1 = Normal, 0 = Abnormal |
| **Blood Glucose Random** | Continuous | Random blood glucose level | mg/dL (Normal: 70-140) |
| **Blood Urea** | Continuous | Blood urea nitrogen level | mg/dL (Normal: 7-20) |
| **Pedal Edema** | Binary | Swelling in feet/ankles | 1 = Yes, 0 = No |
| **Anemia** | Binary | Low hemoglobin condition | 1 = Yes, 0 = No |
| **Diabetes Mellitus** | Binary | Diabetes diagnosis | 1 = Yes, 0 = No |
| **Coronary Artery Disease** | Binary | CAD diagnosis | 1 = Yes, 0 = No |

### Example Test Cases

**Low Risk Patient:**
- Blood Urea: 15.0, Blood Glucose: 95.0
- All binary fields: 0

**High Risk Patient:**
- Blood Urea: 121.0, Blood Glucose: 490.0
- All binary fields: 1

## 🛠️ Technology Stack

- **Backend**: Flask 3.1.2 (Python web framework)
- **Machine Learning**: scikit-learn 1.7.2 (Logistic Regression)
- **Data Processing**: pandas 2.3.3, NumPy 2.2.6
- **Frontend**: HTML5, CSS3 (inline styles)
- **Model Format**: Pickle (serialized model)

## ⚠️ Disclaimer

**IMPORTANT: This application is for educational and demonstration purposes only.**

- This is NOT a medical diagnostic tool
- Predictions should NOT replace professional medical consultation
- Always consult qualified healthcare professionals for accurate diagnosis and treatment
- The model's predictions are estimates based on limited parameters
- Do not make medical decisions based solely on this tool's output

## 📝 Development Notes

### Model Information

- The trained model (`CKD.pkl`) was created using scikit-learn 1.6.1
- Current deployment uses scikit-learn 1.7.2 (may show version warnings)
- Model uses Logistic Regression for binary classification

### Future Enhancements

- Add model retraining capability
- Implement user session management
- Add data visualization for results
- Include educational content about CKD
- Support multiple languages
- Add API endpoints for integration

## 🤝 Contributing

This is an educational project. Suggestions and improvements are welcome.

## 📄 License

Educational use only. Not licensed for commercial or medical use.

---

**Built with ❤️ using Flask and Machine Learning**

*© 2025 Nirvami | AI-Powered Health Screening*

**Last Updated:** November 1, 2025
