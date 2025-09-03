from sentence_transformers import SentenceTransformer, util
import numpy as np
import pandas as pd

import pymorphy3

morph = pymorphy3.MorphAnalyzer()

model = SentenceTransformer("sentence-transformers/all-MiniLM-L12-v2")


import json

with open("answers.json", "r", encoding="utf-8") as f:
  data = json.load(f)
  
all_tags = [item["tag"] for item in data]
all_answers = [item["answer"] for item in data]

    
banword = ["как, он, мы, его, вы, вам, вас, ее, что, который, их, все, они, я, весь, мне, меня, таким, для, на, по, со, из, от, до, без, над, под, за, при, после, во, же, то, бы, всего, итого, даже, да, нет, ой, ого, эх, браво, здравствуйте, спасибо, извините, пожалуйста".replace(",","").split()][0]
def text_clear(query):
    ignorechars = r''',:\—=/|'%*"?<>!-_'''
    query = str(query).lower()
    queryC = ""
    for i in query:
        if i not in ignorechars:
            queryC += i

    banwordC = ""
    for i in queryC.split():
        if i not in banword:
            banwordC += i+" "
    return banwordC

tags = [text_clear(i) for i in all_tags]
answers = [text_clear(i) for i in all_answers]

text_embeddings = model.encode(tags, convert_to_tensor=True)

def semantic_search(query, embeddings, top_n=3):
    query_embedding = model.encode(query, convert_to_tensor=True)
    similarities = util.pytorch_cos_sim(query_embedding, embeddings)[0]

    top_results = np.argsort(similarities.cpu().numpy())[-top_n:][::-1]
    for i in range(len(top_results)):
        print(similarities[top_results[i]], tags[top_results[i]])
    if float(similarities[top_results[0]]) > 0.48:
        return answers[top_results[0]]
    else:
        return "Ваш вопрос перенаправлен администратору"

def preparing_query(query:str):
    print(query.split())
    total_query = ''
    for word in query.split():
        word = morph.parse(word)[0]
        total_query+=word.normal_form+" "
    return total_query
  
def start_ai(query):
    response = semantic_search(query, text_embeddings)
    return response


def final_query_handler(query):
    return start_ai(text_clear(preparing_query(query)))

