from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from db import *

scw = Tk()

scw.geometry('400x500')
scw.title('Pokemon AI')
#root['bg'] = 'red'
scw.maxsize=400
scw.minsize=500
scw.resizable(False, False)

createDB()

def center_window(window):
    window.update_idletasks()
    
    width = window.winfo_width()
    height = window.winfo_height()

    x = (window.winfo_screenwidth() // 2) - (width // 2)
    y = (window.winfo_screenheight() // 2) - (height // 2)

    window.geometry(f'{width}x{height}+{x}+{y}')    

def btnWork():

    df = pd.read_csv('pokemon.csv')
    print(df.head())

    print(df.isna().any())

    df_new = df.drop(columns='Type 2')

    print(df_new.columns)

    print(df_new.isna().any())

    print(df_new.info())

    print(df_new.head())

    attributes = ['HP', 'Attack', 'Defense', 'Sp. Atk', 'Sp. Def', 'Speed']
    X = df_new[attributes]

    classes = ['Type 1']
    y = df_new[classes]

    print(X)
    print(y)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size= 0.20 ,random_state= 42)

    print(X_train.shape, y_train.shape)
    print(X_test.shape, y_test.shape)

    model = RandomForestClassifier(n_estimators=300, criterion='entropy', random_state=0)
    model.fit(X_train, y_train.values.ravel())
    print(model)

    pred = model.predict(X_test)
    print(pred)

    print(y_test)

    print(accuracy_score(y_test, pred))

    print(classification_report(y_test, pred))
    try: 
        new_pokemon = pd.DataFrame([{
            'HP': int(firstWindow.hpEntry.get()),
            'Attack': int(firstWindow.attackEntry.get()),
            'Defense': int(firstWindow.defenseEntry.get()),
            'Sp. Atk': int(firstWindow.spAtkEntry.get()),
            'Sp. Def': int(firstWindow.spDefEntry.get()),
            'Speed': int(firstWindow.speedEntry.get())
        }])

        prediction = model.predict(new_pokemon)

        messagebox.showinfo('showinfo', f"Pokemon Type: {prediction[0]}")
    except ValueError:
        messagebox.showerror('Erro', 'Preencha todos os campos vazios')

def firstWindow():

    scw.withdraw()
        
    root = Toplevel(scw)

    root.geometry('400x500')
    root.title('Pokemon AI')
    #root['bg'] = 'red'
    root.maxsize=400
    root.minsize=500
    root.resizable(False, False)

    center_window(root)

    bg_image = Image.open('pokeimg.png').convert('RGBA')

    overlay_color = (0, 51, 102, 128)
    overlay = Image.new('RGBA', bg_image.size, overlay_color)

    final_image = Image.alpha_composite(bg_image, overlay)

    bg = ImageTk.PhotoImage(final_image)

    #fundo
    canvas = Canvas(root, width=400, height=500, highlightthickness=0)
    canvas.place(x=0, y=0)

    canvas.create_image(0, 0, image=bg, anchor='nw')

    canvas.image = bg

    original_img = Image.open('tit.png')

    resized_img = original_img.resize((250, 80), Image.Resampling.LANCZOS)

    titleImg = ImageTk.PhotoImage(resized_img)

    pk_titulo = Label(
        root, 
        image=titleImg,  
        bg='gray',
        fg='#fff',
        font='Arial 15 bold',
        relief='raised',
        padx='40',
        pady='30',
        width=250,
        height=80
    )

    pk_titulo.pack(pady=(10, 20))

    pk_titulo.image = titleImg

    pk_titulo.lift()

    hpTxt = canvas.create_text(
        110, 130,
        text='HP: ', 
        fill='#fff',
        font='Arial 15 bold',
        anchor='e'
    )

    firstWindow.hpEntry = Entry(
        root, 
        width=18, 
        font='Arial 15',
    )

    canvas.create_window(130, 130, window=firstWindow.hpEntry, anchor='w')

    attackTxt = canvas.create_text(
        110,185,
        text='Attack: ',
        fill='#fff',
        font='Arial 15 bold',
        anchor='e'
    )

    firstWindow.attackEntry = Entry(
        root,
        width=18,
        font='Arial 15'
    )

    canvas.create_window(130, 185, window=firstWindow.attackEntry, anchor='w')

    defenseTxt = canvas.create_text(
        115,240,
        text='Defense: ',
        fill='#fff',
        font='Arial 15 bold',
        anchor='e'
    )

    firstWindow.defenseEntry = Entry(
        root,
        width=18,
        font='Arial 15'
    )

    canvas.create_window(130, 240, window=firstWindow.defenseEntry, anchor='w')

    spAtkTxt = canvas.create_text(
        115,290,
        text='Sp. Atk: ',
        fill='#fff',
        font='Arial 15 bold',
        anchor='e'
    )

    firstWindow.spAtkEntry = Entry(
        root,
        width=18,
        font='Arial 15'
    )

    canvas.create_window(130, 290, window=firstWindow.spAtkEntry, anchor='w')

    spDefTxt = canvas.create_text(
        115,340,
        text='Sp. Def: ',
        fill='#fff',
        font='Arial 15 bold',
        anchor='e'
    )

    firstWindow.spDefEntry = Entry(
        root,
        width=18,
        font='Arial 15'
    )

    canvas.create_window(130, 340, window=firstWindow.spDefEntry, anchor='w')

    speedTxt = canvas.create_text(
        115,390,
        text='Speed: ',
        fill='#fff',
        font='Arial 15 bold',
        anchor='e'
    )

    firstWindow.speedEntry = Entry(
        root,
        width=18,
        font='Arial 15'
    )

    canvas.create_window(130, 390, window=firstWindow.speedEntry, anchor='w')

    pressBtn = Button(
        root,
        text='Click Here',
        fg='#000',
        width=20,
        font='Arial 11 bold',
        command=btnWork
    )

    pressBtn.pack(
        pady=25, 
        side='bottom'
    )

def secondWindow():

    scw.withdraw()
    
    sc = Toplevel(scw)
    
    sc.geometry('400x500')
    sc.title('Pokemon AI')
    #root['bg'] = 'red'
    sc.maxsize=400
    sc.minsize=500
    sc.resizable(False, False)

    center_window(sc)
    
    bg_im = Image.open('pokeimg.png').convert('RGBA')
    
    overlay_col = (0, 51, 102, 128)
    overl = Image.new('RGBA', bg_im.size, overlay_col)
    
    final_ima = Image.alpha_composite(bg_im, overl)
    
    bi = ImageTk.PhotoImage(final_ima)
    
    #fundo
    canv = Canvas(sc, width=400, height=500, highlightthickness=0)
    canv.place(x=0, y=0)
    
    canv.create_image(0, 0, image=bi, anchor='nw')
    
    canv.image = bi
    
    original_i = Image.open('tit.png')
    
    resized_i = original_i.resize((250, 80), Image.Resampling.LANCZOS)
    
    titleI = ImageTk.PhotoImage(resized_i)
    
    pk_titulo = Label(
        sc, 
        image=titleI,  
        bg='gray',
        fg='#fff',
        font='Arial 15 bold',
        relief='raised',
        padx='40',
        pady='30',
        width=250,
        height=80
    )
    
    pk_titulo.pack(pady=(10, 20))
    pk_titulo.image = titleI

    userTx = canv.create_text(
        250, 140,
        text='Username: ', 
        fill='#fff',
        font='Arial 15 bold',
        anchor='e'
    )

    userEntr = Entry(
        sc, 
        width=18, 
        font='Arial 15',
    )

    canv.create_window(100, 190, window=userEntr, anchor='w')

    emailTxt = canv.create_text(
        240, 230,
        text='Emails: ', 
        fill='#fff',
        font='Arial 15 bold',
        anchor='e'
    )

    emailEntry = Entry(
        sc, 
        width=18, 
        font='Arial 15',
    )

    canv.create_window(100, 270, window=emailEntry, anchor='w')

    passTx = canv.create_text(
        250, 320,
        text='Password: ', 
        fill='#fff',
        font='Arial 15 bold',
        anchor='e'
    )
    
    passEntr = Entry(
        sc, 
        width=18, 
        font='Arial 15',
        show="*"
    )
    
    canv.create_window(100, 360, window=passEntr, anchor='w')

    def goBackMain():
        sc.destroy()
        scw.deiconify()    

    goLogIn = canv.create_text(
        290, 420,
        text='Login page', 
        fill='#fff',
        font='Arial 10 bold',
        anchor='e',
    )
    
    canv.tag_bind(goLogIn, "<Button-1>", lambda event: goBackMain())        

    pressBtn = Button(
        sc,
        text='Sign In',
        fg='#000',
        width=20,
        font='Arial 11 bold',
        command=lambda: register(
            userEntr.get(),
            emailEntry.get(),
            passEntr.get()
        )
    )

    pressBtn.pack(
        pady=25, 
        side='bottom'
    )

scw.geometry('400x500')
scw.title('Pokemon AI')
#root['bg'] = 'red'
scw.maxsize=400
scw.minsize=500
scw.resizable(False, False)

center_window(scw)

bg_ima = Image.open('pokeimg.png').convert('RGBA')

overlay_colo = (0, 51, 102, 128)
overla = Image.new('RGBA', bg_ima.size, overlay_colo)

final_imag = Image.alpha_composite(bg_ima, overla)

b = ImageTk.PhotoImage(final_imag)

#fundo
canva = Canvas(scw, width=400, height=500, highlightthickness=0)
canva.place(x=0, y=0)

canva.create_image(0, 0, image=b, anchor='nw')

canva.image = b

original_im = Image.open('tit.png')

resized_im = original_im.resize((250, 80), Image.Resampling.LANCZOS)

titleIm = ImageTk.PhotoImage(resized_im)

pk_titulo = Label(
    scw, 
    image=titleIm,  
    bg='gray',
    fg='#fff',
    font='Arial 15 bold',
    relief='raised',
    padx='40',
    pady='30',
    width=250,
    height=80
)

pk_titulo.pack(pady=(10, 20))
pk_titulo.image = titleIm

userTxt = canva.create_text(
    250, 190,
    text='Username: ', 
    fill='#fff',
    font='Arial 15 bold',
    anchor='e'
)

userEntry = Entry(
    scw, 
    width=18, 
    font='Arial 15',
)

canva.create_window(100, 230, window=userEntry, anchor='w')

passTxt = canva.create_text(
    250, 290,
    text='Password: ', 
    fill='#fff',
    font='Arial 15 bold',
    anchor='e'
)

passEntry = Entry(
    scw, 
    width=18, 
    font='Arial 15',
    show="*"
)

canva.create_window(100, 330, window=passEntry, anchor='w')

goSingInTxt = canva.create_text(
    240, 420,
    text="Don't Have An Acoount? ", 
    fill='#fff',
    font='Arial 10 bold',
    anchor='e',
)

goSingIn = canva.create_text(
    290, 420,
    text='Sign Up', 
    fill='#fff',
    font='Arial 10 bold',
    anchor='e',
)

canva.tag_bind(goSingIn, "<Button-1>", lambda event: secondWindow())

def loginGo():
    if login(userEntry.get(), passEntry.get()):
        firstWindow()

pressBtn = Button(
    scw,
    text='Log In',
    fg='#000',
    width=20,
    font='Arial 11 bold',
    command= loginGo
)

pressBtn.pack(
    pady=25, 
    side='bottom'
)

scw.mainloop()
