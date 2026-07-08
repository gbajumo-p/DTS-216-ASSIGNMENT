#Use Pandas string functions to: Convert all names to lowercase, Extract domain names from email addresses.

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "name": ["John Babs", "Obalolu John", "Tayo Jacob", "Glory Ada" "Naiom Joy",
             "Chinwe Obi", "James Obi", "Jorge Pelumi", "Joy Ireolu", "Rachel Linda"],
    "email": ["johnbabS6@gmail.com", "obalolujohn@gmail.com", "tayojacob@gmail.com",
              "glory1234@gmail.com", "Naiomjoy56@gmail.com", "chinwe.obi@gmail.com",
              "jamesobi6@gmail.com", "jorge@gmail.com", "joy17@gmail.com",
              "rachel14@gmail.com"],
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct"],
    "marks": [65, 55, 58, 80, 86, 57, 72, 68, 85, 78],
    "math_score": [71, 54, 76, 86, 56, 93, 77, 65, 85, 76],
    "science_score": [78, 64, 91, 64, 94, 75, 68, 54, 73, 66],
}
df = pd.DataFrame(data)
df.to_csv("students.csv", index=False)
print(df)

# Convert all names to lowercase
df["name_lower"] = df["name"].str.lower()
print(df[["name", "name_lower"]])

# Extract domain names from email addresses
df["email_domain"] = df["email"].str.split("@").str[1]
print(df[["email", "email_domain"]])

# Plot: Line plot of marks over time
plt.figure(figsize=(8, 5))
plt.plot(df["month"], df["marks"], marker="o", color="tab:blue")
plt.title("Student Marks Over Time")
plt.xlabel("Month")
plt.ylabel("Marks")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("line_plot_marks_over_time.png", dpi=150)
plt.close()
print("\nSaved: line_plot_marks_over_time.png")

# Plot: Histogram of marks distribution
plt.figure(figsize=(8, 5))
plt.hist(df["marks"], bins=6, color="tab:orange", edgecolor="black")
plt.title("Distribution of Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("histogram_marks_distribution.png", dpi=150)
plt.close()
print("Saved: histogram_marks_distribution.png")

# Plot: Scatter plot: math vs science scores
plt.figure(figsize=(8, 5))
plt.scatter(df["math_score"], df["science_score"], color="tab:green")
plt.title("Math Score vs Science Score")
plt.xlabel("Math Score")
plt.ylabel("Science Score")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("scatter_math_vs_science.png", dpi=150)
plt.close()
print("Saved: scatter_math_vs_science.png")