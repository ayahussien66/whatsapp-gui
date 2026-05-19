from tkinter import *
import time

def open_chat(name):
    contact_frame.pack_forget()
    chat_title.config(text=name)
    chat_frame.pack(fill=BOTH, expand=True)

def send_message():
    message = message_entry.get()
    if message.strip() != "":
        timestamp = time.strftime("%H:%M")
        draw_message(f"You: {message}", timestamp, sent=True)
        chat_messages.append(("sent", message))
        message_entry.delete(0, END)

def receive_message(message):
    timestamp = time.strftime("%H:%M")
    draw_message(f"{chat_title.cget('text')}: {message}", timestamp, sent=False)
    chat_messages.append(("received", message))

def draw_message(text, timestamp, sent=True):
    y = len(chat_messages) * 60 + 10
    padding = 10
    bubble_width = 240
    bubble_height = 40

    if sent:
        bubble_color = "#dcf8c6"
        x_text = 390 - bubble_width - 20
    else:
        bubble_color = "#ffffff"
        x_text = 20

    chat_canvas.create_rectangle(
        x_text - padding,
        y,
        x_text + bubble_width,
        y + bubble_height,
        fill=bubble_color,
        outline=""
    )

    chat_canvas.create_text(
        x_text,
        y + 10,
        anchor='nw',
        text=f"{text} ({timestamp})",
        font=("Arial", 10),
        fill="black"
    )

window = Tk()
window.title("WhatsApp")
window.geometry("390x844+400+100")

contact_frame = Frame(window, width=390, height=844)

contact_bg = PhotoImage(file="cobgg.png")
Label(contact_frame, image=contact_bg).place(x=0, y=0, relwidth=1, relheight=1)

Label(
    contact_frame,
    text="WhatsApp",
    font=("Arial", 18, "bold"),
    fg="green",
    bg="#f0f0f0"
).place(x=10, y=40)

image_1 = PhotoImage(file="anonymous.png")
image_2 = PhotoImage(file="anonymous.png")
image_3 = PhotoImage(file="anonymous.png")
image_4 = PhotoImage(file="anonymous.png")
image_5 = PhotoImage(file="anonymous.png")

contacts = [
    ("Aya", image_1),
    ("Habiba", image_2),
    ("Hoda", image_3),
    ("Mai", image_4),
    ("Arwa", image_5)
]

y_position = 250

for name, img in contacts:
    row_frame = Frame(contact_frame, bg="#f0f0f0")
    row_frame.place(x=10, y=y_position, width=370, height=70)

    Label(row_frame, image=img, width=60, height=60).pack(side=LEFT, padx=5)

    Button(
        row_frame,
        text=name,
        font=("Arial", 14),
        anchor="w",
        width=25,
        height=2,
        command=lambda n=name: open_chat(n)
    ).pack(side=LEFT, padx=5, pady=10)

    y_position += 75

chat_frame = Frame(window, width=390, height=844)
chat_frame.pack_propagate(False)

chat_bg = PhotoImage(file="chattt.png")
Label(chat_frame, image=chat_bg).place(x=0, y=0, relwidth=1, relheight=1)

chat_title = Label(
    chat_frame,
    text="Chat",
    font=("Arial", 16, "bold"),
    bg="white"
)
chat_title.place(x=50, y=30, width=200, height=50)

chat_canvas_bg = PhotoImage(file="chat_area_bg.png")

chat_canvas = Canvas(
    chat_frame,
    width=350,
    height=520,
    bg="white",
    highlightthickness=0
)
chat_canvas.place(x=10, y=90)

chat_canvas.create_image(0, 0, anchor='nw', image=chat_canvas_bg)

chat_messages = []

message_entry = Entry(chat_frame, width=40, bd=5)
message_entry.place(x=10, y=638, width=200, height=37)

send_button = Button(
    chat_frame,
    text="Send",
    width=15,
    command=send_message,
    bd=10
)
send_button.place(x=215, y=630)

contact_frame.pack(fill=BOTH, expand=True)

window.after(3000, lambda: receive_message("Hello! How are you?"))

window.mainloop()
