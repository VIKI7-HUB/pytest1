from student import student_details

def test_student_details():
    expected_output = (
        "student Name: vivek\n"
        "usn: 01FE24BCA266\n"
        "division: e\n"
        "age: 19"
    )

    assert student_details("vivek", "01FE24BCA26", "e", 19) == expected_output