def score(grace=5):
    marks=int(input("enter the marks :"))
    marks=marks+grace
    return marks
total_marks=score(10)
total_marks=score(20)
print(total_marks)