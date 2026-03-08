
import os, random
logged_user = ''
logged = False
DATA_FILE = 'students.txt'
QUIZ_FILE = 'quiz_history.txt'

# -------------------- Registration --------------------
def register():
    print("--- Student Registration ---")
    student = {}
    student['name'] = input("Enter Full Name: ")
    student['username'] = input("Enter Username: ")
    student['password'] = input("Enter Password: ")
    student['roll_no'] = input("Enter Roll Number: ")
    student['branch'] = input("Enter Branch: ")
    student['year'] = input("Enter Year (1/2/3/4): ")
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            for line in f:
                data = eval(line.strip())
                if data['username'] == student['username']:
                    print("Username already exists! Try again.")
                    main()
                    return

    with open(DATA_FILE, 'a') as f:
        f.write(str(student) )

    print("Registration Successful!")
    main()

# -------------------- Login --------------------
def login():
    global logged, logged_user
    print("--- Student Login ---")
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    if not os.path.exists(DATA_FILE):
        print("No registered users found! Please register first.")
        main()
        return

    with open(DATA_FILE, 'r') as f:
        for line in f:
            data = eval(line.strip())
            if data['username'] == username and data['password'] == password:
                logged = True
                logged_user = username
                print(f"Welcome {data['name']}! You are logged in.")
                main()
                return

    print("Invalid username or password!")
    main()

# -------------------- Show Profile --------------------
def show_profile():
    global logged_user, logged
    if not logged:
        print("Please login first!")
        main()
        return

    with open(DATA_FILE, 'r') as f:
        for line in f:
            data = eval(line.strip())
            if data['username'] == logged_user:
                print("--- Your Profile ---")
                for k, v in data.items():
                    print(f"{k.capitalize()}: {v}")
                print("-------------------------")
                main()
                return

# -------------------- Update Profile --------------------
def update_profile():
    global logged_user, logged
    if not logged:
        print("Please login first!")
        main()
        return

    students = []
    with open(DATA_FILE, 'r') as f:
        for line in f:
            students.append(eval(line.strip()))

    for student in students:
        if student['username'] == logged_user:
            print("--- Update Profile ---")
            print("Leave blank if you don’t want to change a field.\n")
            for field in ['name',  'branch', 'year', 'address']:
                new_val = input(f"Enter new {field.capitalize()} (old: {student[field]}): ")
                if new_val.strip() != '':
                    student[field] = new_val

    with open(DATA_FILE, 'w') as f:
        for s in students:
            f.write(str(s) )

    print("Profile updated successfully!")
    main()

# -------------------- Logout --------------------
def logout():
    global logged_user, logged
    if not logged:
        print("You are not logged in!")
    else:
        print(f"{logged_user} has been logged out successfully.")
        logged_user = ''
        logged = False
    main()

# -------------------- Quiz Section --------------------
def quiz():
    global logged_user, logged
    if not logged:
        print("Please login first to attempt the quiz!")
        main()
        return

    print("--- Quiz Categories ---")
    print("1. DSA , 2. DBMS,3. Python")
    choice = input("Select category (1/2/3): ")

    if choice == '1':
        category = 'DSA'
        questions = dsa_questions()
    elif choice == '2':
        category = 'DBMS'
        questions = dbms_questions()
    elif choice == '3':
        category = 'Python'
        questions = python_questions()
    else:
        print("Invalid category!")
        main()
        return

    random.shuffle(questions)
    score = 0

    print(f"--- {category} Quiz Started ---")
    for i, q in enumerate(questions[:5], 1):
        print(f"Q{i}: {q['question']}")
        for opt in q['options']:
            print(f"   {opt}")
        ans = input("Enter your answer (A/B/C/D): ").upper()
        if ans == q['answer']:
            score += 1
        print()

    print(f"Your Score: {score}/5")

    history = {'username': logged_user, 'category': category, 'score': score}
    with open(QUIZ_FILE, 'a') as f:
        f.write(str(history) )

    main()

# -------------------- BASIC Question Banks --------------------
def dsa_questions():
    return [
        {"question": "What does DSA stand for?", "options": ["A. Data Structure and Algorithm", "B. Data Science Analysis", "C. Digital System Architecture", "D. None"], "answer": "A"},
        {"question": "Which data structure works on FIFO?", "options": ["A. Stack", "B. Queue", "C. Array", "D. Tree"], "answer": "B"},
        {"question": "Which is a linear data structure?", "options": ["A. Tree", "B. Graph", "C. Array", "D. Heap"], "answer": "C"},
        {"question": "Which operation removes an element from stack?", "options": ["A. Push", "B. Pop", "C. Peek", "D. Delete"], "answer": "B"},
        {"question": "What is used to find shortest path in graph?", "options": ["A. DFS", "B. BFS", "C. Dijkstra", "D. Merge Sort"], "answer": "C"},
    ]

def dbms_questions():
    return [
        {"question": "What is DBMS?", "options": ["A. Data Base Management System", "B. Data Building Management Server", "C. Data Block Main System", "D. None"], "answer": "A"},
        {"question": "Which key uniquely identifies a record?", "options": ["A. Foreign Key", "B. Primary Key", "C. Unique Key", "D. Secondary Key"], "answer": "B"},
        {"question": "Which command is used to get data?", "options": ["A. SELECT", "B. UPDATE", "C. INSERT", "D. DELETE"], "answer": "A"},
        {"question": "Which of these is a type of database?", "options": ["A. Relational", "B. Hierarchical", "C. Network", "D. All"], "answer": "D"},
        {"question": "Which SQL command adds new data?", "options": ["A. ADD", "B. APPEND", "C. INSERT", "D. PUSH"], "answer": "C"},
    ]

def python_questions():
    return [
        {"question": "Python is a ___ language?", "options": ["A. Low Level", "B. High Level", "C. Assembly", "D. Machine"], "answer": "B"},
        {"question": "Which symbol is used for comments?", "options": ["A. //", "B. #", "C. /* */", "D. --"], "answer": "B"},
        {"question": "Which function displays output?", "options": ["A. show()", "B. echo()", "C. print()", "D. write()"], "answer": "C"},
        {"question": "Which data type is mutable?", "options": ["A. Tuple", "B. List", "C. String", "D. Integer"], "answer": "B"},
        {"question": "Which of these is used to take input?", "options": ["A. scanf()", "B. input()", "C. cin>>", "D. read()"], "answer": "B"},
    ]

# -------------------- Exit --------------------
def terminate():
    print("Thank you for using the Student + Quiz System. Goodbye!")
    exit()

# -------------------- Main Menu --------------------
def main():
    print("========== Welcome to LNCT Student System ==========")
    response = input('''
Choose option:
1. Registration
2. Login
3. Show Profile
4. Update Profile
5. Logout
6. Attempt Quiz
7. Exit

Select option (1/2/3/4/5/6/7): ''')

    if response == '1':
        register()
    elif response == '2':
        login()
    elif response == '3':
        show_profile()
    elif response == '4':
        update_profile()
    elif response == '5':
        logout()
    elif response == '6':
        quiz()
    elif response == '7':
        terminate()
    else:
        print("Invalid Choice! Try again.")
        main()

# -------------------- Program Start --------------------
main()


