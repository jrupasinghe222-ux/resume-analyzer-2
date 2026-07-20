from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

print("Loading model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Model loaded!")

sentence1 = "I love machine learning"
sentence2 = "I enjoy artificial intelligence"
sentence3 = "Bananas are yellow."

embedding1 =  model.encode(sentence1)
embedding2 = model.encode(sentence2)
embedding3 = model.encode(sentence3)


similarity12 = cosine_similarity([embedding1],[embedding2, embedding3])
# similarity13 = cosine_similarity([embedding1], [embedding3])
# similarity23 = cosine_similarity([embedding2],[embedding3])

print(similarity12)
# print(similarity13)
# print(similarity23)
