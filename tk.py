import tkinter as tk
root = tk.Tk()
root.title("My First GUI")
def say_hello():
    name = entry.get().lower()
    name = name[::-1]
    label.config(text=f"hello {name}")

entry = tk.Entry(root); entry.pack()
btn = tk.Button(root, text="say hello",command =say_hello); btn.pack()
label = tk.Label(root, text=""); label.pack()
root.mainloop()

 Flask
app = flask(_name_)

@app.route("/")
def home():
    return "hello flask!"

if _name_=="_main_":
    app.run(debug=True)

from flask import request
@app.route("/hello")
def hello(): name=
request.args.get("name","Guest")
return f"Hello{name}"


