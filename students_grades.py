#Task 1. Calculate the Average Grade
def calculate_average(grade1, grade2, grade3):
    return(grade1+grade2+grade3)/3
print(calculate_average)
 
#Task 2. Check if the Student Passed
def check_pass(average):
    if average>=3.0:
        return("Passed")
    else:
        return("Failed")
 
#Task 3. Display Student Results
def display_result(name,average,status):
    print(f"Student: {name} Average grade: {average:.2f} Status: {status}")
    #Main Program
name = "Anna"
grade1 = 3
grade2 = 4
grade3 = 5
    
average = calculate_average(grade1, grade2, grade3)
status = check_pass(average)
display_result(name, average, status)

##testing
name = "Piotr"
grade1 = 2
grade2 = 2
grade3 = 3
average = calculate_average(grade1, grade2, grade3)
status = check_pass(average)
display_result(name, average, status)

name = "Maria"
grade1 = 3
grade2 = 3
grade3 = 3
average = calculate_average(grade1, grade2, grade3)
status = check_pass(average)
display_result(name, average, status)

name = "Jan"
grade1 = 5
grade2 = 5
grade3 = 4
average = calculate_average(grade1, grade2, grade3)
status = check_pass(average)
display_result(name, average, status)

#question 1: Print only shows the result you can't use it again but return keeps the results in the code and we can use it again.
#question 2: Because calculate_average only does an mathematical thing. If we just printed it out it wouldn't check if it's bigger than 3 or not.
#question 3: There would be small and basic parts so you can use it again. But if we just do all of them together we cant use functions seperately.


