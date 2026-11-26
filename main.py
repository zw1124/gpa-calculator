
def gpa(grade):
    gpa = 0
    if grade >= 93:
        gpa = 4.0
    elif grade >= 90:
        gpa = 3.7
    elif grade >= 87:
        gpa = 3.3
    elif grade >= 83:
        gpa = 3.0
    elif grade >=80:
        gpa = 2.7
    elif grade >= 77:
        gpa = 2.3
    elif grade >= 73:
        gpa = 2.0
    elif grade >= 70:
        gpa = 1.7
    elif grade >= 67:
        gpa = 1.3
    elif grade >= 64: 
        gpa = 1.0
    else:
        gpa = 0.0
    return gpa


def gpaCalc():
    n = 1
    a = 0
    grade = []
    gpas = []
    numClass = int(input("how many classes do you attend: "))
    for _ in range (numClass):
        grade.append(float(input(f"What is the grade of your {n} class?")))
        n += 1

    for gpa in range(len(grade)):
        gpas.append(float(gpa(grade[a])))
        a += 1
    return gpas

def main():
    gpas = gpaCalc()
    n=1
    for gpa in range(len(gpas)):
        print(f"{gpa}")
main()
