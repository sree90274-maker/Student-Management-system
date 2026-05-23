
students =[{"student_1": "durga","roll_no": 101,"password": "durga123","attendance": 92,"marks": [78, 85, 90, 88, 80]},
{"student_2":"sita","roll_no":102,"password":"sita123","attendance":90 ,"marks": [92, 81, 76, 89, 95]}]
marks1 = students[0]["marks"]
total1 = marks1[0] + marks1[1] + marks1[2] + marks1[3] + marks1[4]
average1 = total1 / 5
percentage1 = (total1 / 5) * 100
print("Student 1 Total:", total1)
print("Student 1 Average:", average1)
print("Student 1 Percentage:", percentage1)
result = (marks1[0] >= 35 and marks1[1] >= 35 and marks1[2] >= 35 and marks1[3] >= 35 and marks1[4] >= 35)
print("Student 1 Result:", ("PASS" * result) + ("FAIL" * (not result)))
marks2 = students[1]["marks"]
total2 = marks2[0] + marks2[1] + marks2[2] + marks2[3] + marks2[4]
average2 = total2 / 5
percentage2 = (total2 / 5) * 100
print("Student 2 Total:", total2)
print("Student 2 Average:", average2)
print("Student 2 Percentage:", percentage2)
result2 = (marks2[0] >= 35 and marks2[1] >= 35 and marks2[2] >= 35 and marks2[3] >= 35 and marks2[4] >= 35)
print("Student 2 Result:", ("PASS" * result2) + ("FAIL" * (not result2)))
higher = percentage1 > percentage2 
print("Higher Percentage Student:", ("Durga" * higher) + ("Sita" * (not higher)))
scholar1 = (percentage1 > 85 and students[0]["attendance"] > 90)
scholar2 = (percentage2 > 85 and students[1]["attendance"] > 90)
print("Student 1 Scholarship:",("ELIGIBLE" * scholar1) + ("NOT ELIGIBLE" * (not scholar1)))
print("Student 2 Scholarship:",("ELIGIBLE" * scholar2) + ("NOT ELIGIBLE" * (not scholar2)))

roll_input = (input("Enter Roll Number:101"))
password_input = input("Enter Password:durga123")
login1 = (roll_input == students[0]["roll_no"] and password_input == students[0]["password"])
login2 = (roll_input == students[1]["roll_no"] and password_input == students[1]["password"])
print("Login Status:",("LOGIN SUCCESS - Durga" * login1) + ("LOGIN SUCCESS - Sita" * login2) + ("INVALID LOGIN" * (not (login1 or login2))))
print("Student 1 Remaining Attendance:", 75 - students[0]["attendance"])
print("Student 2 Remaining Attendance:", 75 - students[1]["attendance"])