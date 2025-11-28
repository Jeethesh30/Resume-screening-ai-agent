import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd
import os

nltk.download('punkt', quiet=True)

class ResumeRanker:
    def __init__(self, job_description, resumes):
        self.job_description = job_description
        self.resumes = resumes

    def rank(self):
        documents = [self.job_description] + self.resumes
        vectorizer = TfidfVectorizer(stop_words='english')
        tfidf_matrix = vectorizer.fit_transform(documents)
        job_vec = tfidf_matrix[0]
        resume_vecs = tfidf_matrix[1:]
        scores = cosine_similarity(job_vec, resume_vecs)[0]
        return scores

    def rank_and_report(self, resume_files, output_path):
        scores = self.rank()
        df = pd.DataFrame({
            'Resume': resume_files,
            'Score': scores
        })
        df = df.sort_values(by='Score', ascending=False)
        df.to_csv(output_path, index=False)
        return df
