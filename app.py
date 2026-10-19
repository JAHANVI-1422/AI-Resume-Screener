from flask import Flask, request, jsonify, render_template
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from nltk.corpus import stopwords
import nltk
import PyPDF2
import io

nltk.download('stopwords', quiet=True)

app = Flask(__name__, template_folder='.')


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


def get_score(resume_text, jd_text):
    clean_resume = clean_text(resume_text)
    clean_jd = clean_text(jd_text)
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform([clean_jd, clean_resume])
    score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:])[0][0]
    return round(score * 100, 2)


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


    score = get_score(resume, jd)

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


@app.route('/recruiter', methods=['POST'])
def recruiter():
    jd = request.form.get('jd', '')
    results = []

    files = request.files.getlist('resumes')
    names = request.form.getlist('names')

    for i, file in enumerate(files):
        if file.filename != '':
            text = extract_pdf_text(file)
            score = get_score(text, jd)
            name = names[i] if i < len(names) else file.filename

            if score >= 50:
                status = "Strong Match"
                color = "green"
            elif score >= 30:
                status = "Average Match"
                color = "orange"
            else:
                status = "Weak Match"
                color = "red"

            results.append({
                'name': name,
                'score': score,
                'status': status,
                'color': color
            })

    results.sort(key=lambda x: x['score'], reverse=True)
    return jsonify({'results': results})


if __name__ == '__main__':
    app.run(debug=True)
