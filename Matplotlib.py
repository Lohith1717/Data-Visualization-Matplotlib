import matplotlib.pyplot as plt

subjects = ["Math", "Science", "English", "History", "Computer"]
marks = [78, 85, 72, 69, 90]

plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1) 
plt.bar(subjects, marks)
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.title("Bar Chart")

plt.subplot(1, 2, 2)
plt.plot(subjects, marks, marker='o')
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.title("Line Graph")

plt.tight_layout()
plt.show()