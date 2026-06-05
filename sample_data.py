import pandas as pd

cv = pd.read_csv("Processed/cv_processed.csv")
job = pd.read_csv("Processed/job_processed.csv")

cv.sample(1000).to_csv("Processed/cv_sample.csv", index=False)
job.sample(1000).to_csv("Processed/job_sample.csv", index=False)

print("Sample dataset berhasil dibuat")