
import matplotlib.pyplot as plt

# Student data
students = ['A', 'B', 'C', 'D', 'E']
marks = [85, 70, 90, 65, 95]

# Create bar chart
plt.bar(students, marks, color='skyblue')

# Add title and labels
plt.title('Student Marks Visualization')
plt.xlabel('Students')
plt.ylabel('Marks')

# Display values
for i, mark in enumerate(marks):
    plt.text(i, mark + 1, str(mark), ha='center')

# Display chart
plt.show()
