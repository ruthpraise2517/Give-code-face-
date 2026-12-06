 # SUBJECT 1
#INPUT for Subject 1
subject_1 = input("Enter subject 1: ")
mark1 = float(input("Enter marks for subject 1: "))

# Putting a limit on the marks one can enter; between 0 and 100
while mark1 < 0 or mark1 > 100:
  print("Invalid Input. Marks must be between 0 and 100")
  mark1 = float(input("Enter marks for subject 1: "))

  # Assigning grades to the marks
if mark1 >= 80 and mark1 <= 100:
      print ("A, PASS")
elif mark1 >=70 and mark1 <80:
      print ("B, PASS")
elif mark1 >= 60 and mark1 < 70:
      print ("C, PASS")
elif mark1 >= 55 and mark1 < 60:
      print ("D, PASS")
else:
    print ("E, FAIL")     
# SUBJECT 2    
#INPUT for subject 2     
subject_2 = input("Enter subject 2: ")
mark2 = float(input("Enter marks for subject 2: "))

#Putting a limit on the marks one can enter; between 0 and 100
while mark2 < 0 or mark2 > 100:
  print("Invalid Input. Marks must be between 0 and 100")
  mark2 = float(input("Enter marks for subject 2: "))
  #Assigning grades to the marks
if mark2 >= 80 and mark2 <=100:
     print("A, PASS")
elif mark2 >= 70 and mark2 <80:
     print("B, PASS")
elif mark2 >= 60 and mark2 <70:
     print("C, PASS")
elif mark2 >=55 and mark2 <60:
     print("D, PASS")
else:
    print("E, FAIL")

#SUBJECT 3
#INPUT for subject 3
subject_3 = input("Enter subject 3: ")
mark3 = float(input("Enter marks for subject 3: "))

#Putting a limit on the marks one can enter; between 0 and 100
while mark3 < 0 or mark3 > 100:
  print("Invalid Input. Marks must be between 0 and 100")
  mark3 = float(input("Enter marks for subject 3: "))

  #Assigning grades to the marks
if mark3 >= 80 and mark3 <=100:
     print("A, PASS")
elif mark3 >= 70 and mark3 <80:
     print("B, PASS")
elif mark3 >=60 and mark3 <70:
     print("C, PASS")
elif mark3 >= 55 and mark3 < 60:
     print ("D, PASS")
else:
    print("E, FAIL")

# Calculating the average
average= (mark1 + mark2 + mark3)/3
print("Average:", average)

#  Overall Verdict
if average >= 55:
 print("Overall Verdict: PASS")
else:
 print("Overall Verdict: FAIL")


