import pickle

with open("indices.pkl", "rb") as f:
    indices = pickle.load(f)

print(indices)