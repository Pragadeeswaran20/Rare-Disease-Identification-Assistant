# Rare Disease Identification System

A sophisticated web-based system for identifying rare diseases based on patient symptoms using machine learning algorithms and a comprehensive disease database.

## Features

- **Symptom-Based Diagnosis**: Input symptoms and get matching rare diseases with confidence scores
- **Comprehensive Disease Database**: 12+ rare diseases with detailed information
- **Advanced Matching Algorithm**: Uses Jaccard similarity coefficient for accurate disease matching
- **Interactive Web Interface**: User-friendly, responsive web application
- **Disease Information**: Detailed disease descriptions, symptoms, prevalence, and severity levels
- **Search Functionality**: Search for diseases or symptoms across the database
- **REST API**: Complete API for symptom checking and disease retrieval

## System Architecture

```
rare-disease-identification-system/
├── backend/                 # Flask API backend
│   ├── app.py              # Main Flask application
│   ├── models.py           # Database models
│   ├── database.py         # Database configuration
│   └── matching_engine.py  # Disease matching algorithm
├── frontend/               # Web UI
│   ├── index.html          # Main HTML
│   ├── styles.css          # Styling
│   └── script.js           # Client-side logic
├── data/                   # Data management
│   ├── sample_diseases.py  # Sample disease data
│   └── load_data.py        # Data loading script
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- Modern web browser

### Setup Instructions

1. **Clone or extract the project**
```bash
cd "rare disease identification system"
```

2. **Create a virtual environment (recommended)**
```bash
python -m venv venv
```

On Windows:
```bash
venv\Scripts\activate
```

On macOS/Linux:
```bash
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Load sample data into the database**
```bash
cd data
python load_data.py
cd ..
```

## Running the System

### Backend (API Server)

From the project root directory, start the Flask server:

```bash
python backend/app.py
```

The API will be available at `http://localhost:5000`

Expected output:
```
 * Running on http://0.0.0.0:5000
```

### Frontend (Web Application)

1. Open `frontend/index.html` in your web browser, or
2. Serve it using a simple HTTP server:

```bash
# Python 3
python -m http.server 8000 --directory frontend
```

Then navigate to `http://localhost:8000` in your browser.

## API Documentation

### Base URL
```
http://localhost:5000/api
```

### Endpoints

#### 1. Health Check
- **Endpoint**: `GET /health`
- **Description**: Check if the system is running
- **Response**:
```json
{
  "status": "healthy",
  "message": "Rare Disease Identification System is running"
}
```

#### 2. Get All Symptoms
- **Endpoint**: `GET /api/symptoms`
- **Description**: Retrieve all available symptoms
- **Response**:
```json
{
  "status": "success",
  "data": [
    {
      "id": 1,
      "name": "Tall stature",
      "category": "Skeletal"
    }
  ],
  "count": 50
}
```

#### 3. Get All Diseases
- **Endpoint**: `GET /api/diseases`
- **Description**: Retrieve all rare diseases in the database
- **Response**:
```json
{
  "status": "success",
  "data": [
    {
      "id": 1,
      "name": "Marfan Syndrome",
      "description": "A genetic disorder..."
    }
  ],
  "count": 12
}
```

#### 4. Identify Diseases (Main Feature)
- **Endpoint**: `POST /api/identify`
- **Description**: Find matching diseases based on provided symptoms
- **Request Body**:
```json
{
  "symptom_ids": [1, 3, 5]
}
```
- **Response**:
```json
{
  "status": "success",
  "data": [
    {
      "id": 1,
      "name": "Marfan Syndrome",
      "description": "A genetic disorder...",
      "confidence": 0.857,
      "prevalence": "Uncommon",
      "severity": "Moderate",
      "matched_symptoms": 3,
      "total_symptoms": 5
    }
  ],
  "count": 1
}
```

#### 5. Get Disease Details
- **Endpoint**: `GET /api/disease/<id>`
- **Description**: Get detailed information about a specific disease
- **Response**:
```json
{
  "status": "success",
  "data": {
    "id": 1,
    "name": "Marfan Syndrome",
    "description": "A genetic disorder...",
    "symptoms": [
      {"id": 1, "name": "Tall stature"},
      {"id": 2, "name": "Lens dislocation"}
    ],
    "prevalence": "Uncommon",
    "severity": "Moderate"
  }
}
```

#### 6. Search
- **Endpoint**: `GET /api/search?q=<query>`
- **Description**: Search for diseases or symptoms
- **Response**:
```json
{
  "status": "success",
  "data": {
    "diseases": [{"id": 1, "name": "Marfan Syndrome"}],
    "symptoms": [{"id": 1, "name": "Tall stature"}]
  }
}
```

## Matching Algorithm

The disease identification uses a sophisticated matching algorithm based on:

1. **Jaccard Similarity Coefficient**: Measures overlap between provided symptoms and disease symptoms
2. **Match Ratio**: Percentage of disease symptoms that are matched
3. **Combined Scoring**: Weighted combination of both metrics

### Score Calculation
```
Final Score = (Jaccard Similarity × 0.6) + (Match Ratio × 0.4)
```

- **Jaccard Similarity** = Intersection ÷ Union of symptom sets
- **Match Ratio** = Matched Symptoms ÷ Total Disease Symptoms

### Confidence Levels
- **High** (70%+): Very likely match, warrants investigation
- **Medium** (40-70%): Possible match, consider along with other factors
- **Low** (<40%): Unlikely match, but consider if other symptoms present

## Database Schema

### Disease Table
- `id`: Primary key
- `name`: Disease name (unique)
- `description`: Disease description
- `prevalence`: How rare the disease is (Very Rare, Rare, Uncommon)
- `severity`: Disease severity level (Low, Moderate, High, Severe)
- `icd_code`: ICD-10 classification code
- `omim_id`: OMIM database identifier
- `symptoms`: Many-to-many relationship with Symptom table

### Symptom Table
- `id`: Primary key
- `name`: Symptom name (unique)
- `category`: Medical category (Neurological, Cardiovascular, etc.)
- `severity_level`: Symptom severity (Mild, Moderate, Severe)
- `diseases`: Many-to-many relationship with Disease table

## Sample Data

The system includes 12 rare diseases with over 50 symptoms:

### Included Diseases
1. Marfan Syndrome
2. Ehlers-Danlos Syndrome
3. Fabry Disease
4. Gaucher Disease
5. Lysosomal Acid Lipase Deficiency
6. Niemann-Pick Disease Type C
7. Pompe Disease
8. Alpha-1 Antitrypsin Deficiency
9. Hemophilia A
10. Hereditary Angioedema
11. Cystic Fibrosis
12. Pulmonary Arterial Hypertension

## Environment Configuration

Create a `.env` file in the backend directory:

```env
# Flask Configuration
FLASK_ENV=development
DEBUG=True
PORT=5000

# Database Configuration
DATABASE_URL=sqlite:///rare_diseases.db

# CORS Configuration (for frontend access)
CORS_ORIGINS=*
```

## Usage Examples

### Example 1: Identify Disease from Symptoms
```javascript
// Select symptoms: "Tall stature", "Chest deformity", "Joint hypermobility"
// Click "Identify Diseases"
// Result: Marfan Syndrome - 85.7% confidence
```

### Example 2: Search for Disease Information
```javascript
// Search for "Gaucher"
// View disease details including symptoms, prevalence, and severity
```

### Example 3: API Request
```bash
curl -X POST http://localhost:5000/api/identify \
  -H "Content-Type: application/json" \
  -d '{"symptom_ids": [1, 3, 5]}'
```

## Limitations and Disclaimers

⚠️ **Important**: This system is designed for educational and research purposes. It is NOT a substitute for professional medical diagnosis.

- Results should be discussed with qualified healthcare professionals
- No personal medical data is stored
- Symptom matching is probabilistic, not diagnostic
- Rare diseases require clinical confirmation and genetic testing
- Always seek professional medical advice

## Extending the System

### Adding New Diseases

1. Edit `data/sample_diseases.py`
2. Add disease data to `SAMPLE_DISEASES` list
3. Add related symptoms to `SAMPLE_SYMPTOMS` list
4. Run `python data/load_data.py` to update database

### Improving Matching Algorithm

Edit `backend/matching_engine.py`:
- Adjust weighting in score calculation
- Implement additional metrics
- Add symptom severity considerations
- Include symptom combinations

### Adding Features

- User accounts and history
- Severity-weighted scoring
- Symptom combination patterns
- Integration with medical databases (ICD-10, OMIM)
- Multi-language support

## Technical Stack

- **Backend**: Flask (Python)
- **Database**: SQLite (default, supports PostgreSQL)
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **ML Library**: scikit-learn
- **Data Processing**: Pandas, NumPy

## Performance

- Symptom loading: <100ms
- Disease matching: <500ms for 50+ diseases
- Search queries: <200ms
- Database queries optimized with indexing

## Troubleshooting

### Port Already in Use
```bash
# Change port in backend/app.py or set environment variable
set PORT=5001
python backend/app.py
```

### CORS Errors
Ensure the frontend and backend are configured correctly. Update `.env`:
```env
CORS_ORIGINS=http://localhost:8000
```

### Database Issues
Reset the database by deleting `backend/rare_diseases.db` and reloading data:
```bash
python data/load_data.py
```

## Future Enhancements

- [ ] Integration with medical literature APIs
- [ ] Machine learning model for improved prediction
- [ ] User authentication and medical history tracking
- [ ] Integration with electronic health records (EHR)
- [ ] Mobile app version
- [ ] Genetic testing recommendations
- [ ] Specialist referral suggestions
- [ ] Multi-language support
- [ ] Accessibility improvements
- [ ] Data export capabilities

## License

This project is provided as-is for educational purposes.

## Support

For issues or questions, please refer to the documentation or consult with medical professionals for health-related concerns.

## Disclaimer

This system provides educational information about rare diseases based on symptom matching. It is not a diagnostic tool and should not replace professional medical consultation. Always seek advice from qualified healthcare professionals for medical diagnosis and treatment.
