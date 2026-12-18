Candidates=[]
def calculate_score(skills,cgpa,projects,internship):
    score=0
    required_skills={"python","java","sql","javascript"}
    cleaned_skills={skill.strip().lower() for skill in skills if skill.strip()}
    for skill in cleaned_skills:
        if skill in required_skills:
            score += 20
    if cgpa >= 8:
        score += 15
    elif cgpa >= 7:
        score += 10
    if projects >= 3:
        score += 10
    if internship.strip().lower() == "yes":
        score += 10
    return score
def add_candidate():
    name = input("Candidate Name: ").strip()
    cgpa = float(input("Candidate CGPA: "))
    skills = [s.strip() for s in input("Enter skills (separate by comma): ").split(",") ]
    projects = int(input("Enter the projects count: "))
    internship = input("Internship is completed (Yes/No): ").strip()
    score = calculate_score(skills, cgpa, projects, internship)
    candidate = {
        "Name": name,
        "CGPA": cgpa,
        "Skills": skills,
        "Projects": projects,
        "Internship": internship,
        "ATS Score": score,
    }
    Candidates.append(candidate)
    print("ATS Score:", score)
    print("Candidate added successfully!")
def view_candidates():
    if not Candidates:
        print("No Candidates added")
        return
    for candidate in Candidates:
        print("\nCandidate Name:", candidate["Name"])
        print("CGPA:", candidate["CGPA"])
        print("Skills:", ", ".join(candidate["Skills"]))
        print("Projects:", candidate["Projects"])
        print("Internship:", candidate["Internship"])
        print("ATS Score:", candidate["ATS Score"])
def rank_candidates():
    if not Candidates:
        print("No Candidates added")
        return
    sorted_candidates = sorted(Candidates, key=lambda x: x["ATS Score"], reverse=True)
    for rank, candidate in enumerate(sorted_candidates, start=1):
        print(f"{rank}. {candidate['Name']} - Score: {candidate['ATS Score']}")
def shortlist():
    if not Candidates:
        print("No Candidates added")
        return
    for candidate in Candidates:
        if candidate["ATS Score"] >= 60:
            found = True
            print(f"{candidate['Name']} - ATS Score: {candidate['ATS Score']}")
while True:
    print("\nATS Simulation!")
    print("1. Add Candidate")
    print("2. View Candidates")
    print("3. Rank Candidates")
    print("4. Short List Candidates")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        add_candidate()
    elif choice == 2:
        view_candidates()
    elif choice == 3:
        rank_candidates()
    elif choice == 4:
        shortlist()
    elif choice == 5:
        print("Thank you!")
        break
    else:
        print("Invalid choice")
