import matplotlib.pyplot as plt

x_positions = [key + 5 for key in histogram.keys()]
y_values = list(histogram.values())

plt.bar(
    x_positions,
    y_values,
    width=8,
    edgecolor='black'
)

plt.axis([-10, 110, 0, 5])
plt.xticks(range(0, 101, 10))

plt.xlabel("Decile")
plt.ylabel("# of Students")
plt.title("Distribution of Exam 1 Grades")

plt.savefig('img2/viz_grades1.png')
plt.show()
