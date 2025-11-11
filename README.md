A Python-based tool that automatically extracts structured information from resume files. This project leverages the **spaCy** NLP library to parse and understand the content of resumes, turning unstructured text into organized data.



## What It Does

The primary goal of this project is to automate the time-consuming task of screening resumes. It reads a resume file (e.g., .pdf, .docx), processes the text, and extracts key entities such as:

* **Personal Information:** Name, Email Address, Phone Number
* **Education:** University names, Degrees, Graduation Dates
* **Professional Experience:** Company Names, Job Titles, Employment Duration
* **Skills:** Technical skills (e.g., "Python", "SQL", "Tableau") and soft skills

The final output is a structured format, like JSON, which can be easily fed into a database, an applicant tracking system (ATS), or a data analysis tool.

## Features

* **NLP Processing:** Uses **spaCy's** powerful Natural Language Processing pipeline for tokenization, part-of-speech tagging, and entity recognition.
* **Custom Entity Recognition (NER):** Utilizes a custom-trained spaCy NER model (or rule-based `Matcher`) to accurately identify resume-specific entities like `SKILL`, `DEGREE`, and `JOB_TITLE`.
* **Structured Output:** Exports extracted data in a clean, machine-readable JSON format.
* **Extensible:** Built with modular code, making it easy to add new entity types or support different file formats.

## Disclaimer
For security and personal reasons just the python script is being uploaded to this repository. If you want to use it, you should find your trainging data document and download based_config.cfg file from Spacy or any other extra document
