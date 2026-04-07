from flask import Flask, request, jsonify, render_template
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from nltk.corpus import stopwords
import nltk
import PyPDF2
import io
nltk.download('stopwords', quiet=True)

app = Flask(__name__)

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    stop_words = set(stopwords.words('english'))
    words = text.split()
    words = [w for w in words if w not in stop_words]
    return ' '.join(words)

def extract_pdf_text(file):
    pdf_reader = PyPDF2.PdfReader(io.BytesIO(file.read()))
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    jd = request.form.get('jd', '')
    
    if 'resume_file' in request.files and request.files['resume_file'].filename != '':
        resume = extract_pdf_text(request.files['resume_file'])
    else:
        resume = request.form.get('resume', '')
    
    clean_resume = clean_text(resume)
    clean_jd = clean_text(jd)
    
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform([clean_jd, clean_resume])
    score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:])[0][0]
    score = round(score * 100, 2)
    
    if score >= 50:
        message = "Strong Match! You can apply for this job!"
        color = "green"
    elif score >= 30:
        message = "Average Match - Consider improving your skills"
        color = "orange"
    else:
        message = "Weak Match - Please update your resume"
        color = "red"
    
    return jsonify({'score': score, 'message': message, 'color': color})

if __name__ == '__main__':
    app.run(debug=True)