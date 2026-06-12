🎯 SmartHire — AI-Powered Resume Screening & Job Matching System

Show Image
Show Image
Show Image
Show Image
Show Image


SmartHire is a free, open-source AI tool that instantly matches your resume to any job description — giving you a real match score, skill gap analysis, and improvement tips. Built with Python, Flask, NLP, and Machine Learning.




🚀 Live Demo

🔗 Try SmartHire Live →

(No signup needed. Just paste your resume and a job description!)


✨ What It Does

For Job Seekers (Candidate Mode)


📄 Upload your resume as PDF or paste resume text directly
📝 Paste any job description
🤖 Get an instant AI Match Score (0–100%)
🟢🔴 See which skills you have vs. missing
💡 Get personalized suggestions to improve your resume


For Recruiters (Recruiter Mode)


📁 Upload multiple resumes at once
📊 Get an auto-ranked leaderboard of all candidates by match score
🥇🥈🥉 Gold/Silver/Bronze badges for top candidates



🧠 How It Works

Resume Text + Job Description
        ↓
  Text Preprocessing (NLTK)
  - Lowercase, remove special chars, remove stopwords
        ↓
  TF-IDF Vectorization (Scikit-learn)
  - Convert text to numerical vectors
        ↓
  Cosine Similarity Calculation
  - Measure how closely the two documents match
        ↓
  Match Score (%) + Skill Gap Analysis + Suggestions


🛠️ Tech Stack

LayerTechnologyBackendPython, FlaskNLP EngineNLTK, Scikit-learn (TF-IDF + Cosine Similarity)PDF ParsingPyPDF2FrontendHTML5, CSS3, JavaScript (ES6+)DeploymentGunicorn, Hugging Face Spaces


📁 Project Structure

AI-Resume-Screener/
├── app.py              # Flask backend — all routes and NLP logic
├── index.html          # Frontend — candidate & recruiter UI
├── requirements.txt    # Python dependencies
└── README.md


⚙️ Run Locally

bash# 1. Clone the repo
git clone https://github.com/JAHANVI-1422/AI-Resume-Screener.git
cd AI-Resume-Screener

# 2. Install dependencies
pip install -r requirements.txt

# 3. Download NLTK stopwords (first time only)
python -c "import nltk; nltk.download('stopwords')"

# 4. Run the app
python app.py

# 5. Open in browser
# http://127.0.0.1:5000


📸 Screenshots


(Add screenshots of your app here — drag and drop images into GitHub)




🎓 About This Project

SmartHire was built as a Final Year BCA Project at Sri Dev Suman Uttarakhand University, Rishikesh (2023–2026), specializing in AI & Data Science.

Developer: Jahanvi Singh

Guided by: Miss Monika Yadav (BCA Faculty)

Co-Supervisor: Dr. Gaurav Varshney (BCA Coordinator)


🌟 Show Some Love

If this project helped you, please ⭐ star the repo — it helps other job seekers find this tool!

Show Image


📬 Connect

Jahanvi Singh

📧 jahanvi.singh1436@gmail.com

🔗 LinkedIn

💻 GitHub
