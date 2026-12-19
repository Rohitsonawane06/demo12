# Exercise 2: Employee Performance Evaluation
# Scenario: A company evaluates employee performance using a score out of 100. The HR department uses the
# score to assign a performance category.
# Requirements:
# • Accept the employee's performance score (0 to 100).
# • Score 90–100: Excellent.
# • Score 75–89: Very Good.
# • Score 60–74: Good.
# • Score 40–59: Average.
# • Score below 40: Needs Improvement.
# • If the score is below 0 or above 100, display an invalid score message.

employee=int(input('Enter Employee Performance:'))
if employee>90:
    print("Excellent")
elif employee>80:
    print("Very Good")
elif employee>70:
    print("Good")
elif employee>60:
    print("Average")
else:
    print("Improvement ")