class Course:

    
    def __init__(self, title, instructor, capacity):
        self.title = title
        self.instructor = instructor
        self.capacity = capacity
        self.students = []

    
    def enroll(self, name):
        if len(self.students) < self.capacity:
            self.students.append(name)
            print(f"{name} با موفقیت ثبت نام شد.")
        else:
            raise ValueError("ظرفیت دوره تکمیل شده است!")

    
    def get_status(self):
        registered = len(self.students)
        remaining = self.capacity - registered
        percentage = (registered / self.capacity) * 100

        return {
            "registered": registered,
            "remaining": remaining,
            "percentage": percentage
        }

   
    def __str__(self):
        return (
            f"Course: {self.title}\n"
            f"Instructor: {self.instructor}\n"
            f"Registered students: {len(self.students)}"
        )

   
    def __gt__(self, other):
        return len(self.students) > len(other.students)




course1 = Course("Python", "Ali", 3)
course2 = Course("Java", "Sara", 5)



try:
    course1.enroll("Aynaz")
    course1.enroll("Maryam")
    course1.enroll("Nima")
    course1.enroll("Reza")

except ValueError as e:
    print("Error:", e)



try:
    course2.enroll("Zahra")
    course2.enroll("Amir")
    course2.enroll("Sara")

except ValueError as e:
    print("Error:", e)



print("\n--- Course 1 ---")
print(course1)



print("\n--- Course 2 ---")
print(course2)



print("\nCourse 1 Status:")
print(course1.get_status())



print("\nCourse 2 Status:")
print(course2.get_status())



print("\nComparison:")

if course1 > course2:
    print("Course 1 has more students.")

else:
    print("Course 2 has more students.")