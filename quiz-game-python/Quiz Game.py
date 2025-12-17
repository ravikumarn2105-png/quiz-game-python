import tkinter as tk
import random

def load_topics(filename="topic.txt"):
    topics = []
    with open(filename, "r") as f:
        for line in f:
            topic = line.strip()
            if topic:
                 topics.append(topic)
    return sorted(topics)

def load_questions(filename="questions.txt"):
    questions = []
    current_topic = None
    with open(filename, "r") as f:
        for line in f:
            line = line.strip() 
            if not line:
                continue
            if line.startswith("[") and line.endswith("]"):
                current_topic = line[1:-1] 
                continue
            p = line.split(",")
            if len(p) == 6: 
                    qs, op1, op2, op3, op4, ans = p
                    questions.append({
                        "question": qs,
                        "options": [op1, op2, op3, op4],
                        "answer": int(ans),
                        "topic": current_topic
                    })
    return questions

class Quizapp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz App")
        self.root.geometry("600x800")      
        self.score = 0
        self.q_index = 0
        self.player_name = ""   
        self.main_frame = tk.Frame(root)
        self.main_frame.pack(fill="both", expand=True)
        self.topics = load_topics("topic.txt")      
        self.all_questions = load_questions("questions.txt") 
        self.questions = [] 
        self.topic_vars = {}
        self.show_start_menu()

    def show_start_menu(self):
        self._clear_frame()      
        title = tk.Label(self.main_frame, text="Welcome to the Quiz!", font=("Helvetica", 24, "bold"))
        title.pack(pady=20)      
        name_label = tk.Label(self.main_frame, text="Enter your name:", font=("Helvetica", 12))
        name_label.pack(pady=5)      
        self.name_entry = tk.Entry(self.main_frame, font=("Helvetica", 12), width=30)
        self.name_entry.pack(pady=5)
        topic_label = tk.Label(self.main_frame, text="Select a topic to start:", font=("Helvetica", 12, "bold"))
        topic_label.pack(pady=(20, 10))
        self.start_error_label = tk.Label(self.main_frame, text="", font=("Helvetica", 10, "italic"), fg="red")
        self.start_error_label.pack(pady=5)
        checkbox_frame = tk.Frame(self.main_frame)
        checkbox_frame.pack()
        self.topic_vars = {} 
        for topic in self.topics:
            var = tk.BooleanVar()
            self.topic_vars[topic] = var
            cb = tk.Checkbutton(checkbox_frame,text=topic,font=("Helvetica", 14), variable=var,onvalue=True, offvalue=False)
            cb.pack(anchor="w", padx=20)
        start_btn = tk.Button(self.main_frame,text="Start Quiz",font=("Helvetica", 14, "bold"), width=25,command=self.start_quiz)
        start_btn.pack(pady=20)

    def start_quiz(self):
        self.player_name = self.name_entry.get()
        if not self.player_name:
            self.player_name = "Player"      
        selected_topics = [topic for topic, var in self.topic_vars.items() if var.get()]
        if not selected_topics:
            self.start_error_label.config(text="Please select at least one topic.")
            return
        topic_questions = [q for q in self.all_questions if q['topic'] in selected_topics]
        if not topic_questions:
            self.start_error_label.config(text=f"Sorry, no questions found for the selected topics.")
            return            
        self.start_error_label.config(text="")   
        self.score = 0
        self.q_index = 0        
        random.shuffle(topic_questions)
        questions_per_topic = 8
        num_to_ask = len(selected_topics) * questions_per_topic
        num_available = len(topic_questions)
        self.questions = topic_questions[:min(num_to_ask, num_available)]      
        self._clear_frame()          
        self.question_label = tk.Label(self.main_frame, text="", font=("Helvetica", 16), wraplength=580, justify="center")
        self.question_label.pack(pady=20)      
        self.option_buttons = []
        for i in range(4):
            btn = tk.Button(self.main_frame, text="", font=("Helvetica", 12), width=40, command=lambda x=i: self.check_answer(x))
            btn.pack(pady=5)
            self.option_buttons.append(btn)          
        self.feedback_label = tk.Label(self.main_frame, text="", font=("Helvetica", 12, "italic"))
        self.feedback_label.pack(pady=15)      
        self.next_button = tk.Button(self.main_frame, text="Next", font=("Helvetica", 12, "bold"), command=self.next_question, state="disabled")
        self.next_button.pack(pady=10)      
        self.load_question()

    def show_result(self):
        self._clear_frame()       
        result = f"Quiz Over, {self.player_name}!\nYour Score: {self.score}/{len(self.questions)}"
        tk.Label(self.main_frame, text=result, font=("Helvetica", 16, "bold")).pack(pady=20)       
        if self.score == len(self.questions):
            quote = " Excellent! You're a genius!"
        elif self.score > len(self.questions) // 2:
            quote = "Good Job! Keep practicing!"
        else:
            quote = " Don't give up, try again!"        
        tk.Label(self.main_frame, text=quote, font=("Helvetica", 14, "italic")).pack(pady=10)      

    def load_question(self):
        if self.q_index < len(self.questions):
            q = self.questions[self.q_index]
            self.question_label.config(text=f"Q{self.q_index+1}. {q['question']}")          
            for i in range(4):
                self.option_buttons[i].config(text=q["options"][i], state="normal")          
            self.feedback_label.config(text="")
            self.next_button.config(state="disabled")
        else:
            self.show_result()

    def check_answer(self, choice):
        q = self.questions[self.q_index]
        correct = q["answer"]      
        if choice == correct:
            self.score += 1
            self.feedback_label.config(text=" Correct!", fg="green")
        else:
            self.feedback_label.config(text=f" Wrong! Correct was: {q['options'][correct]}", fg="red")          
        for btn in self.option_buttons:
            btn.config(state="disabled")
        self.next_button.config(state="normal")

    def next_question(self):
        self.q_index += 1
        self.load_question()      

    def _clear_frame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = Quizapp(root)
    root.mainloop()