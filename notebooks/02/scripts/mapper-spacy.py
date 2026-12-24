import sys
import spacy

# Disable components not needed for lemmatization
nlp = spacy.load("es_core_news_sm", disable=["parser", "ner"])

for doc in nlp.pipe(sys.stdin, batch_size=200):
    for token in doc:
        if not token.is_punct and not token.is_space and token.is_alpha:
            print(f"{token.lemma_}\t1")
