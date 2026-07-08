#Generating a code using the if-elif-else conditional statement that classify student's scores into grades.
def grade_function(grade):
    if grade >= 70:
        return "A"
    elif grade >= 60:
        return "B"
    elif grade >= 50:
        return "C"
    elif grade >= 45:
        return "D"
    elif grade >= 40:
        return "E"
    else:
        return "F"

#Creating a functions to store five course scores, calculate the average, and assign a grade.
def grade_report(scores): #This line records the scores of the five courses.
    average = sum(scores) / len(scores) #Determines the grade based on average scores
    avg_grade = grade_function(average) #This line of code gives the grade of the average

    print(f"Individual Scores: {scores}") #This line shows the calculated average score.
    print(f"Average Score: {average}") #This line shows the grade of the average score. 
    print(f"Grade: {avg_grade}") #This line shows the result for the Average Grade
    return average, avg_grade

course_scores = [70, 88, 69, 100, 15] #Assigning the Scores for the five courses
grade_report(course_scores) #This lets the scores undergo the calculations for average and grades


#QUESTION 1B: DEMONSTRATE THE USE OF LISTS, TUPLES, DICTIONARIES AND SETS WITH EXAMPLES
#Demonstrating with example the use of List
my_List = ["Ayomide", "Jomiloju", "David", "Daniel"]
my_List.append("Pelumi")
print("Output for List", my_List)

#Demonstrating with example the use of Tuple
my_Tuple = ("Bags", "Money", "Shoes")
print("Output for Tuple:", my_Tuple)

#Demonstrating with example the use of Dictionaries
my_Dict = {
    "Name": "Progress",
    "Course": "DTS 216",
    "Matric No.": "DSA/2024/1065" 
}
print("Output for Dictionary:", my_Dict)
print("Assesing a specific data:", my_Dict["Course"])

#Demonstrating with example, the use of Set
set_int = {2, 67, 45, 41, 35, 86}
print("Set:", set_int)


#QUESTION 1C: SHOW TYPE CONVERSION BETWEEN INT, FLOAT AND STRING
string_val = "74"
int_val = int(string_val)
float_val = float(int_val)
str_val = str(float_val)

print("Output for String to Int:", int_val, "Checking output type:", type(int_val))
print("Output for Int to Float:", float_val, "Checking output type:", type(float_val))
print("Output for Float back to String:", str_val, "Checking output type:", type(str_val))


#QUESTION 1D: IMPLEMENT A PROGRAM THAT USES LOOPS AnD LOOP CONTROL STATEMENTS TO PRINT PRIME NUMBERS BETWEEN 1-100
for number in range(1, 100):
    is_prime = True

    for i in range(2, number):
        if number % i == 0: #This checks the number and divide each number by i(which means divides by 2 to 100) and if it has a reminder then it is a prime number, else it is not
            is_prime = False
            break

    if is_prime:
        print(number)