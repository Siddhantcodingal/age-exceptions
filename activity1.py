try:
    dob=int(input("Enter the year in which you were born:"))
    age=2025-dob
    question=int(input("Enter your current age"))
    if age==question:
        print("The age entered is correct")
        if age%2==0:
            print("The age is an even number")
        else:
            print("The age is an odd number")
    else:
        raise ValueError
except ValueError:
    print(f"The age entered is incorrect")
