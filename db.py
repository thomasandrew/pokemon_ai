import sqlite3
from tkinter import messagebox

def createDB():
    conn = sqlite3.connect('pokemonAI.db')
    cur = conn.cursor()

    cur.execute('''
        CREATE TABLE IF NOT EXISTS user (
            username TEXT PRIMARY KEY,
            email TEXT NOT NULL,
            password TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()

def register(user, e_mail, pwd):

    if user == "" or e_mail == "" or pwd == "":
        messagebox.showwarning("Warning", "please fill in the fields!")
        return

    try:
        conn = sqlite3.connect('pokemonAI.db')
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO user (username, email, password) VALUES (?, ?, ?)", (user, e_mail, pwd)
        )   

        conn.commit()

        messagebox.showinfo("Sucess, Account created!")

    except sqlite3.IntegrityError:
        messagebox.showerror("Error, That username is already taken.")

    finally:
        conn.close()    

def login(user, pwd):

    if user == "" or pwd == "":
        messagebox.showwarning("Warning", "please fill in the fields!")
        return

    
    conn = sqlite3.connect('pokemonAI.db')
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM user WHERE username = ? AND password = ?", (user, pwd)
    )

    result = cur.fetchone()
    conn.close()

    if result:
        messagebox.showinfo("Hello", f'Hello User {user}!')
        return True
    else:
        messagebox.showerror("Erro", "Wrong username or password.") 
        return False   
