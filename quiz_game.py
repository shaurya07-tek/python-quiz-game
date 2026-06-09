score=0
answer=input("what is the capital of UK: ")
if answer == "London":
	print("Correct!")
	score=score + 1
else:
	print("Wrong!")
	
print("your score is: ", score)



answer=input("what is 2+2: ")
if answer == "4":
	print("correct")
	score=score + 1
else:
	print("wrong")
print("your score is: ", score)



answer=input("which is the largest country in the world: ")
if answer=="russia":
	print("correct!")
	score= score + 1
else:
	print("wrong!")
print("your score is: ", score)


answer=input("in which country the statue of liberty located: ")
if answer=="america":
	print("correct! well done! ")
	score = score + 1
else:
	print("wrong! try again! ")
	
print("your score is: ",score)

if score<=3:
	print("keep practicing! ")
else:
	print("excellent")
