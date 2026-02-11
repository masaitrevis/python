age=20

if age>=18:
    print("you can vote")

else:
    print("you cannot vote")

# Nested if

age=10
weight=70

if age>=18:
    if weight>=50:
        print("you can donate")
    else:
        print("you can't donate")
else:
    print("you are underage")

has_id=True
is_student=True

if has_id==True:
    if is_student==True:
        print("you are a student")
    else:
        print("You are not a student")
else:
    print("get id")
