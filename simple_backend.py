"""
Minimal Rare Disease Identification System - NO EXTERNAL DEPENDENCIES
Using only Python standard library for demo purposes
"""
import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import threading

# In-memory database
DISEASES = [
    {
        'id': 1,
        'name': 'Marfan Syndrome',
        'description': 'A genetic disorder affecting connective tissue, characterized by tall stature, lens dislocation, and skeletal abnormalities',
        'symptoms': [1, 2, 3, 4, 5],
        'prevalence': 'Uncommon',
        'severity': 'Moderate'
    },
    {
        'id': 2,
        'name': 'Ehlers-Danlos Syndrome',
        'description': 'A group of rare connective tissue disorders characterized by skin elasticity and joint hypermobility',
        'symptoms': [6, 7, 8, 9],
        'prevalence': 'Rare',
        'severity': 'Moderate'
    },
    {
        'id': 3,
        'name': 'Fabry Disease',
        'description': 'An X-linked lysosomal storage disorder causing progressive complications in kidneys, heart, and nervous system',
        'symptoms': [10, 11, 12],
        'prevalence': 'Very Rare',
        'severity': 'High'
    }
]

SYMPTOMS = [
    {'id': 1, 'name': 'Tall stature', 'category': 'Skeletal'},
    {'id': 2, 'name': 'Lens dislocation', 'category': 'Ophthalmological'},
    {'id': 3, 'name': 'Chest deformity', 'category': 'Skeletal'},
    {'id': 4, 'name': 'Joint hypermobility', 'category': 'Skeletal'},
    {'id': 5, 'name': 'Aortic dilation', 'category': 'Cardiovascular'},
    {'id': 6, 'name': 'Skin hyperelasticity', 'category': 'Dermatological'},
    {'id': 7, 'name': 'Fragile skin', 'category': 'Dermatological'},
    {'id': 8, 'name': 'Poor wound healing', 'category': 'Dermatological'},
    {'id': 9, 'name': 'Vascular fragility', 'category': 'Cardiovascular'},
    {'id': 10, 'name': 'Burning pain extremities', 'category': 'Neurological'},
    {'id': 11, 'name': 'Reduced sweating', 'category': 'Neurological'},
    {'id': 12, 'name': 'Angiokeratomas', 'category': 'Dermatological'},
]

class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        query = parse_qs(parsed_path.query)

        # CORS headers
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

        if path == '/health':
            response = {
                'status': 'healthy',
                'message': 'Rare Disease Identification System is running'
            }
        elif path == '/api/symptoms':
            response = {
                'status': 'success',
                'data': SYMPTOMS,
                'count': len(SYMPTOMS)
            }
        elif path == '/api/diseases':
            response = {
                'status': 'success',
                'data': [{'id': d['id'], 'name': d['name'], 'description': d['description']} for d in DISEASES],
                'count': len(DISEASES)
            }
        elif path.startswith('/api/disease/'):
            disease_id = int(path.split('/')[-1])
            disease = next((d for d in DISEASES if d['id'] == disease_id), None)
            if disease:
                response = {
                    'status': 'success',
                    'data': {
                        'id': disease['id'],
                        'name': disease['name'],
                        'description': disease['description'],
                        'symptoms': [s for s in SYMPTOMS if s['id'] in disease['symptoms']],
                        'prevalence': disease['prevalence'],
                        'severity': disease['severity']
                    }
                }
            else:
                response = {'status': 'error', 'message': 'Disease not found'}
        elif path.startswith('/api/search'):
            q = query.get('q', [''])[0].lower()
            diseases = [{'id': d['id'], 'name': d['name']} for d in DISEASES if q in d['name'].lower()]
            symptoms = [{'id': s['id'], 'name': s['name']} for s in SYMPTOMS if q in s['name'].lower()]
            response = {
                'status': 'success',
                'data': {
                    'diseases': diseases,
                    'symptoms': symptoms
                }
            }
        else:
            response = {'status': 'error', 'message': 'Endpoint not found'}

        self.wfile.write(json.dumps(response).encode())

    def do_POST(self):
        if self.path == '/api/identify':
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length).decode()
            data = json.loads(body)
            symptom_ids = set(data.get('symptom_ids', []))

            results = []
            for disease in DISEASES:
                disease_symptoms = set(disease['symptoms'])
                if not symptom_ids or not disease_symptoms:
                    score = 0
                else:
                    intersection = len(symptom_ids & disease_symptoms)
                    union = len(symptom_ids | disease_symptoms)
                    score = intersection / union if union > 0 else 0

                if score > 0:
                    results.append({
                        'id': disease['id'],
                        'name': disease['name'],
                        'description': disease['description'],
                        'confidence': round(score, 3),
                        'prevalence': disease['prevalence'],
                        'severity': disease['severity'],
                        'matched_symptoms': len(symptom_ids & disease_symptoms),
                        'total_symptoms': len(disease_symptoms)
                    })

            results.sort(key=lambda x: x['confidence'], reverse=True)

            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()

            response = {
                'status': 'success',
                'data': results,
                'count': len(results)
            }
            self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(404)
            self.end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def log_message(self, format, *args):
        pass  # Suppress logging

if __name__ == '__main__':
    server = HTTPServer(('localhost', 5000), RequestHandler)
    print("=" * 50)
    print("Rare Disease Identification System")
    print("=" * 50)
    print("\n✓ API Server running on http://localhost:5000")
    print("\nAPI Endpoints:")
    print("  GET  /health                    - Health check")
    print("  GET  /api/symptoms              - Get all symptoms")
    print("  GET  /api/diseases              - Get all diseases")
    print("  POST /api/identify              - Identify diseases")
    print("  GET  /api/disease/<id>          - Get disease details")
    print("  GET  /api/search?q=<query>      - Search")
    print("\nFrontend: Open http://localhost:8000 in your browser")
    print("          (in another terminal: python -m http.server 8000 --directory frontend)")
    print("\n" + "=" * 50 + "\n")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n\nServer stopped.")
