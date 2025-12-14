class Student:
    def __init__(self, name, house):
        self.name = name
        self.house = house

    def __str__(self):
        return "la"

def main():
    student = get_student()
    print(student)

def get_student():
    name = input("name: ")
    house = input("house: ")
    student = Student(name, house)
    return student



if __name__ == '__main__':
    main()
