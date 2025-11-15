from tkinter import *
import pandas
import random
import os
try:
    data=pandas.read_csv("data/words_to_learn.csv")
except FileNotFoundError:
    originaldata=pandas.read_csv("data/french_words.csv")
    data=originaldata

to_learn=data.to_dict(orient="records")
current_card={}
flip_timer=None

def update_progress():
    # update the small progress label
    try:
        remaining = len(to_learn)
    except Exception:
        remaining = 0
    progress_label.config(text=f"Cards left: {remaining}")

def disable_buttons():
    unknown_button.config(state="disabled")
    known_button.config(state="disabled")


def next_card():
    global current_card,flip_timer
    if flip_timer is not None:
        window.after_cancel(flip_timer)
    if not to_learn:
        # no cards left
        canvas.itemconfig(card_background, image=card_front_img)
        canvas.itemconfig(card_title, text="All done!", fill="black")
        canvas.itemconfig(card_word, text="You've learned all cards.", fill="black")
        update_progress()
        disable_buttons()
        return
    current_card=random.choice(to_learn)
    # show front of the card
    canvas.itemconfig(card_background, image=card_front_img)
    canvas.itemconfig(card_title, text="French", fill="black")
    canvas.itemconfig(card_word, text=current_card["French"], fill="black")
    # schedule flip
    flip_timer = window.after(3000, flip_card)
    update_progress()

def flip_card():
    # show back of the card
    if not current_card:
        return
    canvas.itemconfig(card_background, image=card_back_img)
    canvas.itemconfig(card_title, text="English", fill="white")
    canvas.itemconfig(card_word, text=current_card["English"], fill="white")
def is_known():
    to_learn.remove(current_card)
    data=pandas.DataFrame(to_learn)
    data.to_csv("data/words_to_learn.csv",index=False)
    update_progress()
    if not to_learn:
        # show completion
        canvas.itemconfig(card_background, image=card_front_img)
        canvas.itemconfig(card_title, text="All done!", fill="black")
        canvas.itemconfig(card_word, text="You've learned all cards.", fill="black")
        disable_buttons()
        return
    next_card()

#-----UI SETUP------------------------------------------------------
BACKGROUND_COLOR = "#B1DDC6"
window=Tk()
window.title("flashy")
window.config(padx=50,pady=50, bg=BACKGROUND_COLOR)
canvas=Canvas(width=800 , height=526, highlightthickness=0)
# images for front and back
card_front_img=PhotoImage(file=os.path.join("images","card_front.png"))
card_back_img=PhotoImage(file=os.path.join("images","card_back.png"))
# store image id so we can swap images later
card_background = canvas.create_image(400,263,image=card_front_img)

# text items (start empty)
card_title=canvas.create_text(400,150,font=("Ariel",40,"italic"), text="", fill="black")
card_word=canvas.create_text(400,263,font=("Ariel",60,"bold"), text="", fill="black")
canvas.config(bg=BACKGROUND_COLOR)
canvas.grid(row=0,column=0,columnspan=2)

# progress label
progress_label = Label(text="", bg=BACKGROUND_COLOR, fg="black", font=("Ariel", 12, "normal"))
progress_label.grid(row=2, column=0, columnspan=2, pady=(10,0))

cross_image=PhotoImage(file=os.path.join("images","wrong.png"))
unknown_button=Button(image=cross_image,command=next_card, bd=0)
unknown_button.grid(row=1,column=0)
Label(text="Don't know", bg=BACKGROUND_COLOR).grid(row=3, column=0)

right_image=PhotoImage(file=os.path.join("images","right.png"))
known_button=Button(image=right_image,command=is_known, bd=0)
known_button.grid(row=1,column=1)
Label(text="Known", bg=BACKGROUND_COLOR).grid(row=3, column=1)

# keyboard shortcuts
window.bind("<Left>", lambda event: next_card())
window.bind("<Right>", lambda event: is_known())
window.bind("<space>", lambda event: is_known())

window.resizable(False, False)

# initialize display
update_progress()
next_card()
window.mainloop()

