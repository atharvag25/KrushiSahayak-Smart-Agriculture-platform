# 🌾 KrushiSahayak — Smart Agriculture Platform

> **An AI-powered, full-stack farming assistant that turns soil, weather and local knowledge into clear decisions for Indian farmers.**

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-19.2+-61DAFB.svg)](https://reactjs.org/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange.svg)](https://www.tensorflow.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 📋 Table of Contents

- [About the Project](#-about-the-project)
- [Key Features](#-key-features)
- [Tech Stack](#-tech-stack)
- [Project Architecture](#-project-architecture)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [API Documentation](#-api-documentation)
- [Machine Learning Models](#-machine-learning-models)
- [Regional Intelligence](#-regional-intelligence)
- [Screenshots](#-screenshots)
- [How It Works](#-how-it-works)
- [Roadmap](#-roadmap)
- [Contributing](#-contributing)
- [License and Acknowledgments](#-license-and-acknowledgments)
- [Support](#-support)

---

## 🌍 About the Project

### The problem
- **Uncertain crop choice** — picking a crop without soil data often leads to poor yields.
- **Unpredictable weather** — storms, heat and heavy rain damage crops with little warning.
- **Late disease detection** — by the time a disease is identified, it has often spread.
- **Fertilizer misuse** — over- or under-application raises costs and degrades soil.
- **Language barriers** — most digital tools are English-only and text-heavy.

### The solution
A farmer enters basic soil values and a location. BalirajaSahayak then:

1. Predicts the **top 3 crops** with a Random Forest model plus live weather.
2. Validates them against **geography** using an LLM.
3. Highlights **regional and GI-tagged crops** for Maharashtra.
4. Generates a **day-by-day farming plan** through to harvest.
5. Diagnoses **leaf diseases** from a photo.
6. Recommends **fertilizers with quantities and INR costs**.
7. Sends **email and SMS alerts** for severe weather.
8. Answers questions in **10 Indian languages**, including by voice.

**Audience:** farmers (practical advice), agri-students (applied ML reference), developers (full-stack ML + GenAI example), and researchers (precision-agriculture base).

---

## ✨ Key Features

### 🤖 AI crop recommendation
- **Random Forest** predicts the top 3 crops from N, P, K, pH and live weather.
- **Geographic validation** with Groq LLaMA 3.3 70B corrects predictions that don't fit the location (Kashmir → Apple, Kerala → Coconut, Punjab → Wheat).
- Confidence score and match percentage for every crop.

### 🌾 Maharashtra regional intelligence
- Knowledge base for **22 districts** with primary and secondary crops, seasons and local varieties.
- Surfaces **6 GI-tagged crops**: Alphonso Mango, Nagpuri Orange, Jalgaon Banana, Sangli Turmeric, Poona Fig, Palghar Chikoo.
- Region badges beside ML results and location autocomplete.

### 📅 AI farming plan
- Day-by-day itinerary: Land Preparation → Sowing → Vegetative Growth → Flowering → Harvest.
- Each day lists tasks, quantities, timings and notes; plans are saved with **task tracking**.

### 🌦️ Real-time weather and alerts
- **Live geocoding** via Open-Meteo, so any city works (no hardcoded data).
- Tracks temperature, rainfall, humidity, wind and WMO condition.
- An **hourly scheduler** checks every registered location and sends alerts:

| Trigger | Threshold |
|---------|-----------|
| Thunderstorm | WMO thunderstorm codes |
| Heavy rainfall | > 10 mm/hr |
| Extreme heat | > 42 °C |
| Strong winds | > 50 km/h |
| High humidity | > 90% |

- **Email alerts (recommended for India 🇮🇳):** rich HTML, free, and no DLT registration needed.
- **SMS alerts (Twilio):** work in the US, Canada, UK and Australia; India needs DLT registration (2–4 weeks).

### 🔬 Crop disease detection
- **CNN** on PlantVillage with **38 classes** across Apple, Corn, Grape, Tomato, Potato, Strawberry, Cherry, Peach, Pepper and more.
- Upload a leaf photo → disease name, confidence and treatment advice.

### 🧪 Smart fertilizer recommendation
- **Rule-based engine** that analyses NPK and pH and finds deficiencies.
- **Chemical and organic** options with quantity per acre and cost in INR.
- pH correction: Agricultural Lime (acidic) or Gypsum/Sulfur (alkaline).
- Application timing and methods; optional ANN model support.

### 💬 Multilingual chatbot and 🎤 voice assistant
- Detects the user's language and **replies in the same one**: English, Hindi, Marathi, Punjabi, Tamil, Telugu, Bengali, Gujarati, Kannada, Malayalam.
- Produces step-by-step **action plans** using the farmer's location and soil data.
- **Web Speech API** voice input in English, Hindi and Marathi for hands-free, low-literacy use.

### 🎨 Modern UI/UX
- Dark glassmorphism theme, Material icons, responsive layout and card-based design.
- Colour-coded severity: red (high risk), orange (warning), green (success).

---

## 🏗️ Tech Stack

| Layer | Technology | Purpose |
|-------|------------|---------|
| Backend | **FastAPI**, **Python 3.10+** | REST API |
| Backend | **SQLAlchemy** + **SQLite** | ORM and development database |
| Backend | **TensorFlow/Keras**, **Scikit-learn** | CNN, ANN and Random Forest |
| Backend | **Groq LLaMA 3.3 70B** | Plans, chatbot, validation |
| Backend | **Open-Meteo API** | Free weather data, no key needed |
| Backend | **Twilio**, **APScheduler**, **Pydantic** | SMS, scheduled jobs, validation |
| Frontend | **React 19.2**, **Vite**, **React Router** | UI, build tooling, routing |
| Frontend | **Material-UI**, **Lucide Icons**, **CSS3** | Components, icons, styling |
| Frontend | **Web Speech API** | Voice recognition |

---

## 📁 Project Architecture

```
 Farmer (Web / Voice) ──► React Frontend (Vite) ──► FastAPI Backend
                                                        │
                    ┌───────────────────────────────────┼───────────────┐
                    ▼                                   ▼               ▼
              ML services                        External APIs      SQLite DB
           (RF, CNN, ANN)                 (Groq, Open-Meteo, Twilio)  (inputs, plans,
                                                        ▲            tasks, alerts)
                                      APScheduler (hourly weather job)
```

```
Smart-Agriculture/
├── backend/
│   ├── main.py                    # FastAPI entry point
│   ├── requirements.txt           # Python dependencies
│   ├── .env.example               # Environment template
│   ├── database/                  # base.py (engine), models.py (UserInput, FarmingPlan, Task, Alert)
│   ├── models/                    # schemas.py + trained .pkl / .h5 model files
│   ├── routes/api.py              # All API endpoints
│   ├── services/
│   │   ├── ml_service.py          # Crop, disease, fertilizer inference
│   │   ├── gemini_service.py      # Groq plan, chatbot, validation
│   │   ├── weather_service.py     # Weather, geocoding, severity
│   │   ├── maharashtra_crop_service.py  # Regional knowledge base
│   │   └── sms_service.py         # Twilio alerts
│   └── scheduler/jobs.py          # Hourly weather job
├── frontend/
│   ├── src/
│   │   ├── App.jsx, main.jsx, index.css
│   │   ├── components/            # ChatBot, VoiceAssistant, Toast, LoadingSkeleton
│   │   ├── pages/                 # Home, Input, Recommendation, Dashboard,
│   │   │                          # Fertilizer, DiseaseDetection, Alerts, VoiceAssistant
│   │   ├── i18n/                  # LanguageContext.jsx, translations.js
│   │   └── theme/modernTheme.js   # Design system
│   ├── package.json
│   └── vite.config.js
├── model/
│   ├── PEC_Project.ipynb          # Model training notebook
│   └── *.h5                       # Trained CNN and ANN
├── README.md
├── RUN_PROJECT.md                 # Quick start and troubleshooting
├── FEATURE_IMPLEMENTATION.md
├── FERTILIZER_FEATURE_GUIDE.md
└── MODERN_UI_IMPLEMENTATION.md
```

---

## 🚀 Installation

**Prerequisites:** [Python 3.10+](https://www.python.org/downloads/), [Node.js 18+](https://nodejs.org/), [Git](https://git-scm.com/)

```bash
# 1. Clone
git clone <your-repository-url>
cd Smart-Agriculture

# 2. Backend
cd backend
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # macOS / Linux
pip install -r requirements.txt

# 3. Frontend
cd ../frontend
npm install

# 4. Copy trained models (from project root)
cd ..
cp model/ann_fertilizer_model.h5 backend/models/
cp model/best_cnn_phase1.h5 backend/models/
```

---

## ⚙️ Configuration

```bash
cd backend
cp .env.example .env
```

Edit `.env`:

```env
# Groq API (plans, chatbot, validation)
GROQ_API_KEY=your_groq_api_key_here

# Twilio SMS (optional)
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_FROM_NUMBER=+1234567890

# Numbers that receive alerts (comma-separated)
ALERT_PHONE_NUMBERS=+919876543210,+919876543211
```

> 🔒 Never commit `.env`. Keep it in `.gitignore`.

**Groq key (free):** sign up at the [Groq Console](https://console.groq.com/) → *API Keys* → create a key → paste into `.env`.
**Twilio (optional):** sign up at [Twilio](https://www.twilio.com/try-twilio) → copy Account SID and Auth Token → get a phone number.
**Weather:** Open-Meteo needs no API key.

---

## 🎯 Usage

```bash
# Terminal 1 — backend
cd backend
python -m uvicorn main:app --reload --port 8000

# Terminal 2 — frontend
cd frontend
npm run dev
```

| Service | URL |
|---------|-----|
| Frontend | http://localhost:5173 |
| Backend API | http://localhost:8000 |
| Swagger docs | http://localhost:8000/docs |

**Typical journey:** choose a language → enter N, P, K, pH and a location (e.g. *Nashik*) → view crop recommendations → generate a farming plan → check fertilizer needs → upload a leaf photo if a crop looks unhealthy → register for alerts → ask the chatbot or voice assistant anything else.

---

## 📚 API Documentation

Base URL: `http://localhost:8000` (interactive docs at `/docs`).

| # | Method | Endpoint | Purpose |
|---|--------|----------|---------|
| 1 | POST | `/input` | Save soil input |
| 2 | GET | `/recommend?input_id=1` | Crop recommendations |
| 3 | POST | `/generate-plan?input_id=1` | AI farming plan |
| 4 | GET | `/weather?location=Nashik` | Real-time weather |
| 5 | POST | `/disease-detect` | Leaf disease diagnosis |
| 6 | POST | `/fertilizer-recommend` | Fertilizer advice |
| 7 | POST | `/chat` | Multilingual chatbot |
| 8 | POST | `/register-phone?phone=+91...` | Register for alerts |
| 9 | GET | `/alerts` | List alerts |
| 10 | GET | `/tasks` | List plan tasks |

### Example: save soil input and get recommendations
```http
POST /input
{ "N": 40, "P": 30, "K": 45, "pH": 6.5, "location": "Nashik" }
```
```http
GET /recommend?input_id=1
```
```json
{
  "top_crops": ["Grapes", "Onion", "Tomato"],
  "scores": [0.92, 0.87, 0.81],
  "regional_crops": [
    { "name": "Grapes", "region": "Nashik", "gi_tag": true,
      "best_season": "June-October",
      "local_varieties": ["Thompson Seedless", "Sharad Seedless"] }
  ]
}
```

### Example: weather
```json
{
  "temperature": 28.5, "rainfall": 0, "humidity": 65, "wind_speed": 12,
  "condition": "Partly cloudy", "is_severe": false, "severity": "Low"
}
```

### Example: disease detection (`multipart/form-data`, field `file`)
```json
{
  "disease": "Tomato - Early blight",
  "confidence": 0.9234,
  "treatment": "Apply fungicide (chlorothalonil). Remove lower infected leaves."
}
```

### Example: fertilizer recommendation
```http
POST /fertilizer-recommend
{ "n": 25, "p": 20, "k": 30, "ph": 5.5, "crop": "Rice", "location": "Pune" }
```
```json
{
  "recommendations": [
    { "nutrient": "Nitrogen (N)", "status": "Moderately Deficient",
      "primary_fertilizer": { "name": "Urea", "quantity_per_acre": "30 kg", "cost_estimate": 180 },
      "organic_alternative": { "name": "Vermicompost", "quantity_per_acre": "500 kg", "cost_estimate": 2500 } }
  ],
  "ph_correction": { "issue": "Acidic Soil", "solution": "Apply Agricultural Lime", "cost_estimate": 300 },
  "cost_summary": { "chemical_fertilizers": 1195, "organic_fertilizers": 5500 }
}
```

### Example: chatbot
```http
POST /chat
{ "message": "Which crop is best for black soil in Nashik?", "history": [], "context": { "location": "Nashik" } }
```
```json
{
  "reply": "For black soil in Nashik, the best crops are Cotton, Soybean, and Wheat...",
  "language": "English",
  "plan": [ { "title": "Soil Testing", "description": "Conduct a soil test to check NPK and pH" } ],
  "plan_title": "Action Plan"
}
```

---

## 🧠 Machine Learning Models

| Model | Algorithm | Inputs | Result | Data |
|-------|-----------|--------|--------|------|
| **Crop recommendation** | Random Forest | N, P, K, pH, temperature, humidity, rainfall | Top 3 crops, ~92% test accuracy | Custom, 2,200+ samples |
| **Disease detection** | CNN (128×128×3; Conv2D, MaxPool, Dropout, Dense softmax) | Leaf image | 38 classes, ~94% validation accuracy | PlantVillage, 54,000+ images |
| **Fertilizer** | ANN | N, P, K, pH, crop type | Fertilizer type and quantity, ~89% test accuracy | Custom NPK dataset |

**Files:** `crop_rf_model.pkl`, `Label_rf_model.pkl`, `best_cnn_phase1.h5`, `ann_fertilizer_model.h5`.
**Retraining:** open `model/PEC_Project.ipynb` in Jupyter.
The fertilizer feature also has a **rule-based engine** that works without the ANN and adds cost analysis.

---

## 🗺️ Regional Intelligence

| Region | Districts |
|--------|-----------|
| **Konkan** | Ratnagiri, Sindhudurg, Raigad, Palghar |
| **Nashik region** | Nashik, Dhule, Jalgaon |
| **Pune region** | Pune, Ahmednagar, Satara, Solapur, Sangli, Kolhapur |
| **Vidarbha** | Nagpur, Amravati, Wardha, Yavatmal, Akola, Buldhana |
| **Marathwada** | Chhatrapati Sambhajinagar, Latur, Nanded, Beed, Dharashiv |
| **Mumbai** | Mumbai, Thane |

| GI-tagged crop | Region | Best season |
|----------------|--------|-------------|
| Alphonso (Hapus) Mango | Ratnagiri, Sindhudurg | March – June |
| Nagpuri Mandarin Orange | Nagpur, Amravati | November – February |
| Jalgaon Banana | Jalgaon | Year-round |
| Sangli Turmeric | Sangli | January – March |
| Poona Fig (Anjeer) | Pune (Purandar) | June – September |
| Palghar Chikoo (Sapota) | Palghar (Dahanu) | December – April |

Each district entry stores primary and secondary crops, best planting seasons, local varieties, GI status and notes on soil, climate and irrigation.

---

## 📸 Screenshots

> Add your images to `docs/screenshots/` with these names.

| Page | Preview |
|------|---------|
| Home | ![Home](docs/screenshots/home.png) |
| Soil input | ![Input](docs/screenshots/input.png) |
| Recommendations | ![Recommendations](docs/screenshots/recommendations.png) |
| Farming plan | ![Dashboard](docs/screenshots/dashboard.png) |
| Disease detection | ![Disease](docs/screenshots/disease.png) |
| Fertilizer | ![Fertilizer](docs/screenshots/fertilizer.png) |
| Alerts | ![Alerts](docs/screenshots/alerts.png) |
| Chatbot | ![Chatbot](docs/screenshots/chatbot.png) |

---

## ⚙️ How It Works

### 1. Crop recommendation pipeline
1. The farmer submits **N, P, K, pH and a location**.
2. The backend **geocodes the location** and fetches live temperature, humidity and rainfall from Open-Meteo.
3. The **Random Forest** model combines soil and weather data and returns the top 3 crops with confidence scores.
4. **Groq LLaMA 3.3 70B** checks each crop against the real geography and corrects mismatches.
5. For Maharashtra locations, the **regional knowledge base** adds GI-tagged crops, seasons and local varieties.

### 2. Farming plan generation
1. The farmer picks a recommended crop.
2. The LLM receives the crop, soil values, location and weather context.
3. It returns a structured JSON plan split into phases and days.
4. Every task is stored in the database so progress can be tracked and marked complete.

### 3. Disease detection
1. A leaf image is uploaded and resized to 128 × 128 pixels.
2. The **CNN** predicts one of 38 disease classes.
3. The result is mapped to a plain-language treatment recommendation.

### 4. Fertilizer analysis
1. Soil N, P, K and pH are compared with ideal ranges for the chosen crop.
2. Each deficiency is matched to a chemical product and an organic alternative.
3. Quantity per acre and cost in INR are calculated, along with any pH correction.

### 5. Alerts
1. **APScheduler** runs a job every hour.
2. The job fetches weather for every registered location.
3. If a severity threshold is crossed, an alert is saved and sent by email or SMS with recommended actions.

### 6. Chatbot and voice
1. Speech is converted to text in the browser through the Web Speech API.
2. The message, history and farmer context are sent to `/chat`.
3. The LLM detects the language, replies in it and attaches an action plan.

---

## 🛣️ Roadmap

- [ ] Pest risk prediction with preventive measures
- [ ] Market price prediction and sell/store guidance
- [ ] Smart irrigation based on soil moisture and weather
- [ ] Multimodal disease detection (image + text + voice)
- [ ] Farm analytics dashboard (yield, soil health, weather trends)
- [ ] PDF report generator
- [ ] React Native mobile app
- [ ] Offline mode
- [ ] Community forum for farmers

---

## 🤝 Contributing

1. **Fork** the repository.
2. **Create a branch:** `git checkout -b feature/your-feature-name`
3. **Commit:** `git commit -m "Add your feature"`
4. **Push:** `git push origin feature/your-feature-name`
5. **Open a Pull Request.**

Guidelines: follow PEP 8 (Python) and ESLint (React), write clear commit messages, comment complex logic, update docs for new features, and test before submitting.

---

## 📄 License and Acknowledgments

Released under the **MIT License** — see [LICENSE](LICENSE).

---

⭐ **If this project helps you, please star it!**

**Built with ❤️ for Indian farmers**
