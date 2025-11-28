from flask import Flask, request, render_template, redirect, url_for
import os
from resume_screening.parser import ResumeParser, JobDescriptionParser
from resume_screening.ranker import ResumeRanker
import pandas as pd

app = Flask(__name__, static_folder='templates')
UPLOAD_FOLDER = 'uploads'
RESUME_FOLDER = os.path.join(UPLOAD_FOLDER, 'resumes')
JOB_DESC_FILE = os.path.join(UPLOAD_FOLDER, 'job_description.txt')
OUTPUT_FILE = 'ranked_resumes.csv'

os.makedirs(RESUME_FOLDER, exist_ok=True)

@app.route('/', methods=['GET', 'POST'])
def index():
    success = error = None
    if request.method == 'POST':
        try:
            job_desc = request.form['job_description']
            with open(JOB_DESC_FILE, 'w', encoding='utf-8') as f:
                f.write(job_desc)
            resume_count = 0
            for file in request.files.getlist('resumes'):
                if file.filename:
                    file.save(os.path.join(RESUME_FOLDER, file.filename))
                    resume_count += 1
            if resume_count == 0:
                error = 'No resumes uploaded.'
            else:
                success = f'Successfully uploaded {resume_count} resume(s).'
                return redirect(url_for('results'))
        except Exception as e:
            error = f'Error: {str(e)}'
    return render_template('index.html', success=success, error=error)

@app.route('/results')
def results():
    jd_parser = JobDescriptionParser()
    job_desc = jd_parser.parse(JOB_DESC_FILE)
    resume_parser = ResumeParser()
    resume_files = [os.path.join(RESUME_FOLDER, f) for f in os.listdir(RESUME_FOLDER)
                    if f.lower().endswith(('.pdf', '.docx', '.txt'))]
    resumes = [resume_parser.parse_resume(f) for f in resume_files]
    ranker = ResumeRanker(job_desc, resumes)
    df = ranker.rank_and_report(resume_files, OUTPUT_FILE)
    # Prepare candidate data for Jinja2 table
    candidates = []
    for idx, row in df.iterrows():
        candidates.append({
            'resume': row['Resume'],
            'score': row['Score'],
            # Add more fields if needed
        })
    resume_count = len(df)
    top_score = df['Score'].max() if resume_count else 0
    avg_score = df['Score'].mean() if resume_count else 0
    return render_template(
        'results.html',
        candidates=candidates,
        resume_count=resume_count,
        top_score=top_score,
        avg_score=avg_score,
        download_link=url_for('download_results')
    )
@app.route('/download')
def download_results():
    from flask import send_file
    return send_file(OUTPUT_FILE, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
