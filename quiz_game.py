print("WElcome to my computer quiz! ")

Playing = input("Do you want to play? ")

if Playing.lower() != "yes":
    quit()

print("Okay! Let's a play :) ")
score = 0

answer = input("What does CPU standard for? ")
if answer.lower() == "central processing unit":
    print("Correct!")
    score += 1

else:
    print("Incorrect!")

answer = input("What does GPU stand for?")
if answer.lower() == "graphics processing unit":
    print("Correct!")
    score += 1


else:
    print("Incorrect!")
  
answer = input("What does RAM stand for?")
if answer.lower() == "random access memory":
    print("Correct!")
    score += 1

else:
    print("Incorrect!")
  
answer = input("What does PSU stand for?")
if answer.lower() == "power supply":
    print("Correct!")
    score += 1

else:
    print("Incorrect!")

print("You got " + str(score) + " Questions correct!")
print("Your score: " + str((score/4)*100) + "%")

