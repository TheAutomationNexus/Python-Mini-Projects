print("-_"*18)
print("Student Gradebook & GPA Calculator")
print("_-"*18,"\n")
def grade_from_score(score):
    """To convert a 0-100 score into(Grade_letter,CGPA) tuple."""
    if score>=90:
        return "A",4.0
    elif score>=80:
        return "B",3.0
    elif score>=70:
        return "C",2.0
    elif score>=60:
        return "D",1.0
    else:
        return "F",0.0
    
def calculate_GPA(courses):
    if not courses:
        return 0.0,0.0

    Total_points=0.0
    Total_credits=0.0
    Total_score=0.0

    for course in courses:
        credits=course["credits"]
        score=course["score"]
        _,points=grade_from_score(score)
        Total_points+=points*credits
        Total_score+=score
        Total_credits+=credits
    gpa=Total_points/Total_credits if Total_credits>0 else 0.0
    avg_score=Total_score/len(courses)
    return round(gpa,2), round(avg_score,2)

courses=[]
while True:
    try:
        cmd=input("\n1.Add course\n2.View Gradesheet and GPA \n3.Clear Courses \n4.Exit\n")
        if cmd=="4":
            print("GoodBye")
            break
        elif cmd=="1":
            name=input("Enter name of course:\n").strip().capitalize()
            if not name:
                print("Course cannot be empty")
                continue
            try:
                credit=float(input("Enter Credit hours:\n"))
                if credit<=0:
                    print("Invalid Input.Try Again.")
                    continue
                score=float(input("Enter score of course:\n"))
                if score<0 or score>100:
                    print("Enter score between 0 to 100")
                    continue
                courses.append({
                    "name":name,
                    "credits":credit,
                    "score":score
                    })
                print(f"Added {name}")
            except ValueError:
                print("Invalid Input. Try Again.")
                continue
        elif cmd=="2":
            if not courses:
                print("Gradebook is empty.")
                continue
            for course in courses:
                letter,points=grade_from_score(course["score"])
                print(f" {course['name']} | Credits: {course['credits']}"
                      f" Score : {course['score']} | Grade: {letter} ({points})")

            gpa,avg_score=calculate_GPA(courses)
            print(f"GPA:{gpa} || Average Score: {avg_score}")
        elif cmd=="3":
            if not courses:
                print("Gradebook is empty.")
                continue
            else:
                courses.clear()
                print("All courses clear.")
        else:
            print("Only enter between 1 to 4.")
    except ValueError:
        print("Try Again.")
        
                      
