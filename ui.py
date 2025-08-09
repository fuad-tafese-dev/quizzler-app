THEME_COLOR = "#375362"
from quiz_brain import QuizBrain
from tkinter import *
class QuizInterface:
    def __init__(self, quiz: QuizBrain):
        self.quiz_brain = quiz
        self.window = Tk()
        self.window.title("Quizzer")
        self.window.config(padx=50, pady=50, bg=THEME_COLOR)
        self.score = 0
        self.score_label = Label(text=f"Score: {self.score}", bg=THEME_COLOR,fg="white",font=("Arial", 20, "bold"))
        self.score_label.grid(row=0, column=1)
        self.canvas = Canvas(width=500, height=450, bg="white", highlightthickness=0)
        self.question_text = self.canvas.create_text(250, 225, text="", fill="black", width=490, font=("Arial", 20, "italic"))
        self.canvas.grid(row=1,column=0, columnspan=2, pady=(20, 20))
        right_button_img = PhotoImage(file="./images/true.png")
        self.right_button_button = Button(image=right_button_img, borderwidth=0, command=self.right_answer)
        self.right_button_button.grid(row=2, column=0)
        wrong_button_img = PhotoImage(file="./images/false.png")
        self.wrong_button_button = Button(image=wrong_button_img, borderwidth=0, command=self.wrong_answer)
        self.wrong_button_button.grid(row=2, column=1)
        self.get_next_question()
        self.window.mainloop()

    def get_next_question(self):
        q_l = self.quiz_brain.next_question()
        self.canvas.itemconfig(self.question_text, text=q_l)
    def right_answer(self):
        if self.quiz_brain.check_answer("true"):
            self.score+= 1
            self.score_label.config(text=f"Score: {self.score}")
            self.change_color("green")
        else:
            self.change_color("red")
        if self.quiz_brain.still_has_questions():
            self.get_next_question()
        else:
            self.canvas.itemconfig(self.question_text, text=f"this is the end of questions your total score is {self.score}/{self.quiz_brain.question_number} ")
            self.right_button_button.config(state="disabled")
    def wrong_answer(self):
        if self.quiz_brain.check_answer("false"):
            self.score += 1
            self.score_label.config(text=f"Score: {self.score}")
            self.change_color("green")
        else:
            self.change_color("red")
        if self.quiz_brain.still_has_questions():
            self.get_next_question()
        else:
            self.canvas.itemconfig(self.question_text, text=f"this is the end of questions your total score is {self.score}/{self.quiz_brain.question_number} ")
            self.wrong_button_button.config(state="disabled")


    def change_color(self, color):
        self.canvas.config(bg=color)
        self.window.after(1000, lambda: self.canvas.config(bg="white"))

