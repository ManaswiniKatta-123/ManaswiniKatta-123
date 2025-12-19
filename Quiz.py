q1='''Is python case sensitive when dealing with identifiers?
a. yes
b. No
c. machine independent
d. None'''


q2='''which of the following is not a keyword?
a. eval
b. assert
c. local
d. pass'''


q3='''which one of these is floor division operator?
a. /
b. //
c. %
d. None'''


q4='''what is output of 3+6**2?
a. 81
b. 39
c. 78
d. 45'''

questions={q1:"a",q2:"a",q3:"b",q4:"b"}
name=input("Enter your name:")
print("Hello", name, "Welcome to quiz")
score=0
for i,j in questions.items():
   print(i)
   option=input("Do you want to skip this question(yes/no):")
   if option=="yes":
      continue
   answer=input("Enter your answer(a/b/c/d):")
   if answer==questions[i]:
      print("Correct answer you got 1 point")
      score=score+1
      print("current score:",score)
   else:
      print("wrong answer you lost 1 point")
      print("current score:",score)
print("Final score:",score)


