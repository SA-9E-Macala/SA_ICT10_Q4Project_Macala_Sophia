from pyscript import document

class Student:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        return f"I'm {self.name}. I am from {self.section}, and my favorite subject is {self.favorite_subject}."

students = [
    Student("Sophia Macala", "10-Emerald", "Social Studies"),
    Student("Lesvie Mae Fernandez", "10-Emerald", "Science"),
    Student("Simrat Kaur", "10-Emerald", "English"),
]

def toggle_students(e):
    output = document.getElementById("output")
    button = document.getElementById("toggleBtn")

    if button.value == "Show All Students":
        output.innerHTML = "<strong>Student Introductions:</strong><br><br>"

        for student in students:
            output.innerHTML += f"• {student.introduce()}<br>"

        button.value = "Hide All Students"
    else:
        output.innerHTML = ""
        button.value = "Show All Students"


# adds new student
def add_student(e):
    output = document.getElementById("output")

    name = document.getElementById("name").value.strip()
    section = document.getElementById("section").value.strip()
    favorite_subject = document.getElementById("favorite_subject").value.strip()

    if name == "" or section == "" or favorite_subject == "":
        output.innerHTML = "❌ Please fill out all fields before adding a new student."
        return

    # checks for duplicates
    for student in students:
        if (
            student.name.lower() == name.lower() and
            student.section.lower() == section.lower() and
            student.favorite_subject.lower() == favorite_subject.lower()
        ):
            output.innerHTML = "❌ This student is already in the list. Duplicate entries are not allowed."
            return

    new_student = Student(name, section, favorite_subject)
    students.append(new_student)

    output.innerHTML = f"✅ New student added successfully!<br><br>{new_student.introduce()}"

    # clears input fields after adding
    document.getElementById("name").value = ""
    document.getElementById("section").value = ""
    document.getElementById("favorite_subject").value = ""