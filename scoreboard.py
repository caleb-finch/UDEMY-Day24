from turtle import Turtle
ALIGNMENT = "center"
FONT = ('Times New Roman', 20, 'normal')

class Scoreboard(Turtle):
    
    def __init__(self):
        super().__init__()
        self.score = 0
        self.high_score = 0
        self.penup()
        self.hideturtle()
        self.goto(0,270)
        self.pencolor("white")
        self.show_score()
        

    def show_score(self):
        self.clear()
        self.write(arg=f"Score: {self.score} High Score: {self.high_score}", align=ALIGNMENT, font=FONT)
    
    def add_point(self):
        self.score += 1
        self.show_score()

    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
        self.score = 0
        self.clear()
        self.write(f"Score: {self.score}", align=ALIGNMENT, font=FONT)

    # def game_over(self):
    #     self.goto(0,0)
    #     self.write(arg=f"    GAME OVER\nYOU KINDA SUCK", move=False, align=ALIGNMENT, font=FONT)