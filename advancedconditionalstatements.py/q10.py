# Take score and print performance message.

score = int(input("enter the score : "))
if score>=80 and score<=100:
    print("excellent")
elif score<=79 and score>=60:
    print("super")
elif score<=59 and score>=40:
    print("good")
else:
    print("need improvement")