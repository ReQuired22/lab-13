import tkinter as tk
import random
apple=random.randrange(0,600,20)
dur='Right'
game_over=False
new_game_button=None
score=0
snake=[(60,60),(40,60),(20,60)]

def on_key_press(event):
    global dur
    key=event.keysym.lower()
    if key =='a' and dur !='Right':
        dur='Left'
    elif key =='d' and dur !='Left':
        dur='Right'
    elif key =='w' and dur !='Down':
        dur='Up'
    elif key =='s' and dur !='Up':
        dur='Down'

def create_apple():
    while True:
        x=random.randrange(0, 600, 20)
        y=random.randrange(0, 600, 20)
        if (x, y) not in snake:
            return (x, y)

def restart_game():
    global snake, dur, game_over, apple, new_game_button, score
    if new_game_button:
        new_game_button.destroy()
        new_game_button=None
    snake=[(60, 60), (40, 60), (20, 60)]
    dur='Right'
    score=0
    game_over=False
    apple=create_apple()
    tick()

def tick():
    global snake, dur, apple, game_over, new_game_button, score
    if game_over:
        return
    canvas.delete('all')
    for i in snake:
        x,y=i
        canvas.create_rectangle(x, y, x+20, y+20, fill='green')
    ax, ay = apple
    canvas.create_oval(ax, ay, ax + 20, ay + 20, fill='red')

    canvas.create_text(50, 20, text=f'Счёт: {score}', fill='white', font=('Arial', 16, 'bold'))

    headx, heady =snake[0]
    if dur=='Right':
        headx +=20
    elif dur=='Left':
        headx -=20
    elif dur=='Up':
        heady -=20
    elif dur=='Down':
        heady +=20
    new_head =(headx, heady)
    if (headx < 0 or headx >= 600 or heady < 0 or heady >= 600) or (new_head in snake):
        game_over=True
        canvas.create_text(300, 250, text='ИГРА ОКОНЧЕНА', fill='white', font=('Arial', 26, 'bold'))
        canvas.create_text(300, 300, text=f'Ваш счёт: {score}', fill='yellow', font=('Arial', 18))
        new_game_button=tk.Button(root, text='Новая игра', font=('Arial', 16), command=restart_game, bg='green', fg='white', width=12, height=1)
        canvas.create_window(300, 360, window=new_game_button)
    snake.insert(0, new_head)
    if new_head ==apple:
        score += 1
        apple=create_apple()
    else:
        snake.pop()
    root.after(100,tick)
root=tk.Tk()
root.title('Snake')
root.resizable(False, False)
canvas=tk.Canvas(width=600, height=600, background='black')
canvas.pack()
root.bind('<Key>', on_key_press)
apple=create_apple()
root.after(100,tick)
root.mainloop()