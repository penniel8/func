
def admit_student(name, age, email, grade):
    eligible_grades = ['A', 'B', 'C']
    student_profiles = {}

    if grade in eligible_grades:
        profile = {
            'name': name,
            'age': age,
            'email': email,
            'grade': grade
        }
        student_profiles[name] = profile
        return f"Congratulations {name}, you have been admitted to our school", profile
    else:
        return f"Sorry {name}, you are not eligible for admission"
    
# Example usage:
result = admit_student("Alice", 14, "alice@gmail.com", "B")
print(result)       