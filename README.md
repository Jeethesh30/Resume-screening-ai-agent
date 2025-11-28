# Resume Screening Agent

A Python project to rank resumes based on job descriptions using NLP techniques.

## Overview
Resume Screening Agent automates the process of ranking candidate resumes against job descriptions using natural language processing. It parses various resume formats, matches them to job requirements, and outputs ranked results to help recruiters shortlist candidates efficiently.

## Features
- Parse resumes (PDF, DOCX, TXT)
- Parse job descriptions
- NLP-based matching and ranking
- Output ranked results (CSV/TXT)

### Limitations
- Accuracy depends on resume formatting and job description clarity.
- Limited support for highly unstructured or image-based resumes.
- Ranking is based on textual similarity, not semantic understanding.

## Tech Stack & APIs Used
- Python 3.8+
- NLP: spaCy, scikit-learn, NLTK
- File parsing: pdfminer, python-docx
- Interface: Streamlit (demo)
- Data: CSV, TXT
- Other dependencies: See requirements.txt

## Usage

### Setup & Run Instructions
1. Clone the repository:
   ```
   git clone <your-repo-link>
   cd resume-screening-agent
   ```
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Place resumes and job description files in the appropriate folders.
4. Run the main script to generate ranked results:
   ```
   python main.py
   ```
5. (Optional) Launch the demo interface:
   ```
   streamlit run app.py
   ```

## Working Demo
- https://resume-screening-ai-agent-1.onrender.com

## Git Repository
- https://github.com/Jeethesh30/Resume-screening-ai-agent

## Architecture Diagram
![Architecture Diagram]

    A[User Uploads Resumes & Job Description] --> B[Parsing Module]
    B --> C[NLP Processing]
    C --> D[Matching & Ranking Engine]
    D --> E[Output Layer (CSV/TXT/Streamlit)]

### Architecture Overview
1. **Input Layer**: Users upload resumes (PDF, DOCX, TXT) and job descriptions.
2. **Parsing Module**: Extracts text from resumes and job descriptions using file parsers.
3. **NLP Processing**: Cleans and vectorizes text using NLP libraries (spaCy, NLTK, scikit-learn).
4. **Matching & Ranking Engine**: Compares resumes to job descriptions using similarity metrics and ranks candidates.
5. **Output Layer**: Displays ranked results via CSV/TXT or through the Streamlit interface.

## Potential Improvements
- Add semantic matching using transformer models (e.g., BERT).
- Support for image-based resumes (OCR).
- Integration with ATS platforms.
- Enhanced UI for recruiters.
