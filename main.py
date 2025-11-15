from tkinter import *
import pandas
import random
try:
    data=pandas.read_csv("data/words_to_learn.csv")
except FileNotFoundError:
    originaldata=pandas.read_csv("data/french_words.csv")
    data=originaldata

to_learn=data.to_dict(orient="records")
current_card={}
flip_timer=None

def next_card():
    global current_card,flip_timer
    if flip_timer is not None:
        window.after_cancel(flip_timer)
    current_card=random.choice(to_learn)
    canvas.itemconfig(card_title,text="French")
    canvas.itemconfig(card_word,text=current_card["French"])
    flip_timer=window.after(3000, flip_card)

def flip_card():
    canvas.itemconfig(card_title,text="English")
    canvas.itemconfig(card_word, text=current_card["English"])
def is_known():
    to_learn.remove(current_card)
    data=pandas.DataFrame(to_learn)
    data.to_csv("data/words_to_learn.csv",index=False)
    next_card()

#-----UI SETUP------------------------------------------------------
BACKGROUND_COLOR = "#B1DDC6"
window=Tk()
window.title("flashy")
window.config(padx=50,pady=50, bg=BACKGROUND_COLOR)
window.after(3000,flip_card)
canvas=Canvas(width=800 , height=526)
card_front_img=PhotoImage(file="images/card_front.png")
canvas.create_image(400,263,image=card_front_img)
card_title=canvas.create_text(400,150,font=("Ariel",40,"italic"))
card_word=canvas.create_text(400,263,font=("Ariel",60,"bold"))
canvas.config(bg=BACKGROUND_COLOR)
canvas.grid(row=0,column=0,columnspan=2)
cross_image=PhotoImage(file="images/wrong.png")
unknown_button=Button(image=cross_image,command=next_card)
unknown_button.grid(row=1,column=0)
right_image=PhotoImage(file="images/right.png")
known_button=Button(image=right_image,command=is_known)
known_button.grid(row=1,column=1)
next_card()
window.mainloop()

