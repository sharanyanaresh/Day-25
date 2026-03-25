import pandas as pd

# Problem types
print("Spam detection → Supervised Classification")
print("Customer grouping → Unsupervised Learning")
print("Robot learning → Reinforcement Learning")
print("House price → Regression")
print("Recommendation system → Unsupervised")

# Dataset
df = pd.DataFrame({
    "feature1":[10,20,30,40],
    "feature2":[1,2,3,4],
    "target":[100,200,300,400]
})

X = df[["feature1","feature2"]]
y = df["target"]

print(X)
print(y)