# 9. Movie or Short Video
# If a person has at least 2 hours of free time, suggest a movie; otherwise, suggest a short video.
# Test Case 1
# Input: Free time: 3 hours
# Output: Watch a movie
# Test Case 2
# Input: Free time: 1 hour
# Output: Watch a short video


num = int(input("Enter Your Free Time "))
if num > 2:
    print("Watch a Movie")
else:
    print("Watch a Short Video")