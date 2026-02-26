import tkinter as tk
from tkinter import messagebox
import random

word_data = [
    { "word":"conviction",
      "choices":["mistake","truth", "theory", "certainty"],
      "answer":"certainty"
    },
    {"word":"kindred",
     "choices":["political","alike","busy","lawless"],
     "answer":"alike"
    },
    {"word": "precarious",
     "choices": ["dangerous", "idealistic", "cast-off", "minor"],
     "answer": "dangerous"
    },
    {"word": "formidable",
     "choices": ["endless", "impressive", "rebellious", "shallow"],
     "answer": "impressive"
    },
    {"word": "conjecture",
     "choices": ["weight", "scale", "guess", "demonstration"],
     "answer": "guess"
    },
    {"word": "bespoke",
     "choices": ["pale faced", "repeated", "custom-made", "eloquent"],
     "answer": "custom-made"
    },
    {"word": "debacle",
     "choices": ["disaster", "setback", "excitement", "start"],
     "answer": "disaster"
    },
    {"word": "detrimental",
     "choices": ["cheap", "tiny", "harmful", "sorry"],
     "answer": "harmful"
    },
    {"word": "tenure",
     "choices": ["term", "appearance", "departure", "lifespan"],
     "answer": "term"
    },
    {"word": "purported",
     "choices": ["blessed", "advanced", "supposed", "relieved"],
     "answer": "supposed"
    }
]

random.shuffle(word_data)

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Vocabulary Quiz")
        self.root.geometry("500x400")

        self.index = 0
        self.score = 0

        self.score_label = tk.Label(root, text="Score: 0", font=("Sylfaen", 20))
        self.score_label.pack(pady=10)

        self.question_label = tk.Label(root, text="", font=("Sylfaen", 24), wraplength=450)
        self.question_label.pack(pady=20)

        self.buttons = []
        for i in range(4):
            btn = tk.Button(
                root,
                text="",
                font=("Sylfaen", 14),
                width=25,
                command=lambda i=i: self.check_answer(i)
            )
            btn.pack(pady=5)
            self.buttons.append(btn)

        self.show_question()

    def show_question(self):
        if self.index < len(word_data):
            question = word_data[self.index]
            self.question_label.config(
                text=f"Choose the best meaning of:\n\n{question['word']}"
            )

            for i, choice in enumerate(question["choices"]):
                self.buttons[i].config(text=choice)
        else:
            self.finish_quiz()

    def check_answer(self, choice_index):
        selected = self.buttons[choice_index].cget("text")
        correct = word_data[self.index]["answer"]

        if selected == correct:
            self.score += 1
            self.score_label.config(text=f"Score: {self.score}")

        self.index += 1
        self.show_question()

    def finish_quiz(self):
        messagebox.showinfo(
            "Quiz Finished  ",
            f"Final Score: {self.score} / {len(word_data)}"
        )
        self.root.quit()

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()

