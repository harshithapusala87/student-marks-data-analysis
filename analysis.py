import pandas as pd
import matplotlib.pyplot as plt
print("Student Marks Data Analysis")
data = {
    "Name": ["Rahul","Anjali","Kiran","Sneha","harshi"],
    "Maths": [78,92,65,88,92],
    "Science": [85,88,70,90,80],
    "English":[80,75,90,80,85]
}

df = pd.DataFrame(data)

print(df)

df["Avarage"] = (df["Maths"]+df["Science"]+df["English"])/3
print(df)

top_student = df.loc[df["Avarage"].idxmax()]
print("Top student details:")
print(top_student)

sub_avg=df[["Maths","Science","English"]].mean()

sub_avg.plot(kind="bar")
plt.title("Subject Average Marks")
plt.xlabel("Subjects")
plt.ylabel("Average marks")
plt.show()