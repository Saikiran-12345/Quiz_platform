from tkinter import *

# Step 1: Initialize the window
root = Tk()
root.title("Quiz App")
root.geometry("600x500")

# Step 2: Define questions using a dictionary
quiz_dict = {
    1: {
        "question": "total number of hearts present in the human body",
        "options": ["1", "2", "3", "6"],
        "answer": "1",
        "answered": False
    },
    2: {
        "question": "Python is a ___?",
        "options": ["Snake", "Language", "Game", "IDE"],
        "answer": "Language",
        "answered": False
    },
    3: {
        "question": "How many layers present in the OSI model in the computer Networks",
        "options": ["4","8","12","7"],
        "answer": "7",
        "answered": False
    },
    4: {
        "question": """ s="sai00kiran00123"
                        l=list[p for p in s.split("0") if p]
                        print(l[0])

                         """,
        "options": ["sai", "00", "ram" "123", "0"],
        "answer": "sai",
        "answered": False
    },
    5: {
        "question": "total number of keywords present in python language",
        "options": ["12","35","16","32"],
        "answer": "35",
        "answered": False
    }
    

}

# Step 3: Variables to track user selection and score
selected_option = StringVar()
score = 0

# Step 4: Heading label
Label(root, text="Choose a Question Number:", font=("Arial", 14)).pack(pady=10)

# Step 5: Show buttons for each question
def show_question_buttons():
    for q_num in quiz_dict:
        if not quiz_dict[q_num]["answered"]:
            Button(root, text=f"Question {q_num}", command=lambda q=q_num: display_question(q)).pack(pady=5)

show_question_buttons()

# Step 6: Display selected question and options
def display_question(q_num):
    selected_option.set(None)
    for widget in root.winfo_children():
        widget.pack_forget()

    q_data = quiz_dict[q_num]
    Label(root, text=f"Q{q_num}: {q_data['question']}", font=("Arial", 14)).pack(pady=10)

    for opt in q_data["options"]:
        Radiobutton(root, text=opt, variable=selected_option, value=opt, font=("Arial", 12)).pack(anchor="w")

    Button(root, text="Submit Answer", command=lambda: check_answer(q_num)).pack(pady=20)

# Step 7: Check answer and update score
def check_answer(q_num):
    global score
    if selected_option.get() == quiz_dict[q_num]["answer"]:
        score += 1
    quiz_dict[q_num]["answered"] = True

    for widget in root.winfo_children():
        widget.pack_forget()

    Label(root, text="✅ Answer submitted!", font=("Arial", 14), fg="green").pack(pady=10)

    # Check if all questions are answered
    if all(quiz_dict[q]["answered"] for q in quiz_dict):
        show_final_score()
    else:
        show_question_buttons()
# Step 8: Show final score
def show_final_score():
    total = len(quiz_dict)
    Label(root, text=f"🏁 Quiz Completed!", font=("Arial", 16)).pack(pady=10)
    Label(root, text=f"Your Final Score: {score} / {total}", font=("Arial", 14)).pack(pady=5)

    percentage = (score / total) * 100
    feedback = "🌟 Excellent!" if percentage >= 80 else "👍 Good job!" if percentage >= 50 else "💪 Keep practicing!"
    Label(root, text=f"Percentage: {percentage:.2f}%", font=("Arial", 12), fg="blue").pack(pady=5)
    Label(root, text=feedback, font=("Arial", 12)).pack(pady=5)
# Step 9: Run the app
root.mainloop()