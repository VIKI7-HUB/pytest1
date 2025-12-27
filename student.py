def student_details(name, usn,division, age):
    result = (
        f"student Name: {name}\n"
        f"student usn: {usn}\n"
        f"division: {division}\n"
        f"age: {age}"
    )
    return result

if __name__ == "__main__":
    name = "vivek"
    usn = "01FE24BCA266"
    division = "E"
    age = 19

    print(student_details(name,usn, division, age))