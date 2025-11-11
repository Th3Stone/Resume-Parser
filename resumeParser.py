import spacy 
from spacy.tokens import DocBin
from tqdm import tqdm
import json
from sklearn.model_selection import train_test_split
import sys, fitz


cv_data = json.load(open('ADD YOUR TRAINING DATA PATH', 'r', encoding='utf-8'))
print(f"Total data entries: {len(cv_data)}") 

def get_spacy_doc(file, data):
    nlp = spacy.blank('en')
    db = DocBin()
    for text, annot in tqdm(data, desc="Processing data"):
        doc = nlp.make_doc(text)
        annot_entities = annot.get('entities', [])

        ents = [] 
        entity_indices = set() 

        for start, end, label in annot_entities:
            skip_entity = False
            for idx in range(start, end): 
                if idx in entity_indices:
                    skip_entity = True
                    break
            if skip_entity: 
                continue
            
            entity_indices.update(range(start, end))

            try:
                span = doc.char_span(start, end, label=label, alignment_mode='strict')
            except Exception:
                continue

            if span is None:
                err_data = f"[{start}, {end}]  {text}\n"
                file.write(err_data)
            else:
                ents.append(span)
        
        try:
            doc.ents = ents
            db.add(doc)
        except Exception:
            pass

    return db 

train, test = train_test_split(cv_data, test_size=0.3, random_state=42)

print(f"Training data size: {len(train)}")
print(f"Test data size: {len(test)}")

file = open('error.txt', 'w', encoding='utf-8')

db_train = get_spacy_doc(file, train)
db_train.to_disk('train_data.spacy')

db_test = get_spacy_doc(file, test)
db_test.to_disk('test_data.spacy')

file.close()

print(f"Number of docs in test set: {len(db_test)}")

# Training Command
# python -m spacy train "data/training/config.cfg" --output ./output --paths.train ./train_data.spacy --paths.dev ./test_data.spacy

#Lets hard code text to see if it works: 

print("\n--- Model Test ---")
try:
    nlp = spacy.load('E:/Python Projects roadmap/Resume Parser/output/model-best')
    #Uncomment to use hard coded data: 
  #  doc = nlp('my name is Jose Piedahita. I am a Data Analyst, I have 2 years of expirience')

 #   for ent in doc.ents:
   #     print(ent.text,' ----->>>', ent.label_)
except Exception as e:
    print(f"Could not load model for testing. Train the model first.")
    print(f"Error: {e}")

#loading the ACUTAL CV  
fname = 'ADD YOUR CV PATH'
doc = fitz.open(fname)

text = ' '
for page in doc:
    text = text + str([page.get_text()])

text = text.strip()
text = ' ' .join(text.split())

doc = nlp(text)

for ent in doc.ents:
    print(ent.text,' ----->>>', ent.label_)
