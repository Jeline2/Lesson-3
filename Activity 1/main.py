import matplotlib.pyplot as plt
students_names=["Jeline","Amna","Thrishan","Ammena","Abha","Samah","Christon","Priya"]
students_marks=[12,46,50,33,43,42,33,24]
marks_perc=[]
for x in students_marks:
    res=(x/50)*100
    marks_perc.append(res)
print(marks_perc)
def line_chart_of_students_and_marks():
    plt.plot(students_names,students_marks)
    plt.title("Students Mark Graph")
    plt.xlabel("Students Name")
    plt.ylabel("Students Marks")
    plt.show()

line_chart_of_students_and_marks()
def percentage_bar_chart():
    plt.bar(students_names,marks_perc)
    plt.xlabel("Students name")
    plt.ylabel("Marks Percentage")
    plt.show()

percentage_bar_chart()