import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

np.random.seed(7475)

random_int = np.random.randint(1,101,size=1000)

list_mean = []
for i in range(3000):
    sample_i = np.random.choice(random_int, size=50, replace=True)
    mean_i = float(np.mean(sample_i))
    list_mean.append(mean_i)

plt.figure(figsize=(8,5))
plt.hist(list_mean, bins=30, edgecolor="black", alpha=0.7)

# add mean line
plt.axvline(np.mean(list_mean), color="red", linestyle="dashed", linewidth=2, label="Mean")

plt.xlabel("Mean value")
plt.ylabel("Frequency")
plt.title("Distribution of Bootstrap Sample Means (Matplotlib)")
plt.legend()
plt.show()

print(random_int.mean())
print(np.mean(list_mean))
