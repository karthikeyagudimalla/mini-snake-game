from tkinter import *
from math import sin,cos,radians
import random




def game():

    global r_job
    r_job=None
    global l_job
    l_job=None
    global u_job
    u_job=None
    global d_job
    d_job=None
    global collision_job
    collision_job=None
    global condition_job
    condition_job=None

    global score
    score=0
    
    def on_enter(event):
        def move():
            global r_job
            canvas.move(snake,10,0)
            r_job=canvas.after(100,move)
        canvas.delete(start)
        canvas.unbind("<space>")
        move()


    def on_quit():
        root.quit()


    def on_left(event):
        global r_job
        global u_job
        global d_job
        def move():
            global l_job
            canvas.move(snake,-10,0)
            l_job=canvas.after(100,move)

        if r_job:
            root.after_cancel(r_job)
            r_job=None
        if u_job:
            root.after_cancel(u_job)
            u_job=None
            x1,y1,x2,y2=canvas.coords(snake)
            x2=x1+sin(radians(90))+50
            y2=y1-cos(radians(90))
            canvas.coords(snake,x1,y1,x2,y2)            

        if d_job:
            root.after_cancel(d_job)
            d_job=None
            x1,y1,x2,y2=canvas.coords(snake)
            x2=x1+sin(radians(270))-50
            y2=y1-cos(radians(270))
            canvas.coords(snake,x1,y1,x2,y2)

        move()

    def on_right(event):
        global l_job
        global u_job
        global d_job
        def move():
            global r_job
            canvas.move(snake,10,0)
            r_job=canvas.after(100,move)

        if l_job:
            root.after_cancel(l_job)
            l_job=None
        if u_job:
            root.after_cancel(u_job)
            u_job=None
            x1,y1,x2,y2=canvas.coords(snake)
            x2=x1+sin(radians(90))+50
            y2=y1-cos(radians(90))
            canvas.coords(snake,x1,y1,x2,y2) 

        if d_job:
            root.after_cancel(d_job) 
            d_job=None
            x1,y1,x2,y2=canvas.coords(snake)
            x2=x1+sin(radians(270))-50
            y2=y1-cos(radians(270))
            canvas.coords(snake,x1,y1,x2,y2) 

        move()

    def on_up(event):
        global r_job
        global l_job
        global d_job
        def move():
            global u_job
            canvas.move(snake,0,-10)
            u_job=canvas.after(100,move)
        
        if r_job:
            root.after_cancel(r_job)
            r_job=None
            x1,y1,x2,y2=canvas.coords(snake)
            x2=x1+sin(radians(90))
            y2=y1-cos(radians(90))+50
            canvas.coords(snake,x1,y1,x2,y2)
        
        if l_job:
            root.after_cancel(l_job)
            l_job=None
            x1,y1,x2,y2=canvas.coords(snake)
            x2=x1+sin(radians(270))
            y2=y1-cos(radians(270))-50
            canvas.coords(snake,x1,y1,x2,y2)

        if d_job:
            root.after_cancel(d_job)
            d_job=None

        move()


    def on_down(event):
        global r_job
        global l_job
        global u_job
        def move():
            global d_job
            canvas.move(snake,0,10)
            d_job=canvas.after(100,move)

        if r_job:
            root.after_cancel(r_job)
            r_job=None
            x1,y1,x2,y2=canvas.coords(snake)
            x2=x1+sin(radians(90))
            y2=y1-cos(radians(90))+50
            canvas.coords(snake,x1,y1,x2,y2)            

        if l_job:
            root.after_cancel(l_job)
            l_job=None
            x1,y1,x2,y2=canvas.coords(snake)
            x2=x1+sin(radians(270))
            y2=y1-cos(radians(270))-50
            canvas.coords(snake,x1,y1,x2,y2)   
   
        if u_job:
            root.after_cancel(u_job)
            u_job=None
        move()

    def collision():
        global score
        global collision_job
        x1,y1,x2,y2=canvas.coords("food")

        j1,k1,j2,k2=canvas.coords(snake)


        if (-5<y1-k1<5 and -5<x1-j1<5) or (-5<y2-k2<5 and -5<x2-j2<5):
            score+=1
            canvas.delete("food")
            x1=random.randint(130,1070)
            y1=random.randint(80,720)
            canvas.create_oval(x1,y1,x1+10,y1+10,fill="gold",tags="food")
            print(f"score: {score}")
        collision_job=canvas.after(10,collision)


    def condition():
        global r_job
        global u_job
        global d_job
        global l_job
        global collision_job
        global condition_job
        global score
        x1,y1,x2,y2=canvas.coords(snake)

        if x1<=100 or y1<=50 or x2>=1100 or y2>=750:
            if r_job:
                root.after_cancel(r_job)
                r_job=None
            if l_job:
                root.after_cancel(l_job)
                l_job=None
            if u_job:
                root.after_cancel(u_job)
                u_job=None
            if d_job:
                root.after_cancel(d_job)
                d_job=None
            if collision_job:
                root.after_cancel(collision_job)
                collision_job=None
            root.unbind("<Up>")
            root.unbind("<Down>")
            root.unbind("<Left>")
            root.unbind("<Right>")
            canvas.create_text(600,400,text=f"Score: {score}",font=("calibri",27),fill="red")
            return
        condition_job=canvas.after(5,condition)


    root=Tk()
    root.bind("<Left>",on_left)
    root.bind("<Right>",on_right)
    root.bind("<Up>",on_up)
    root.bind("<Down>",on_down)
    root.bind("<space>",on_enter)
    root.protocol("WM_DELETE_WINDOW",on_quit)

    canvas=Canvas(root,height=800,width=1200,bg="White")
    canvas.pack(expand=True)

    wall=canvas.create_rectangle(100,50,1100,750,width=10,fill="Black",outline="red")

    start=canvas.create_text(600,400,text="Press Space Bar to start the game",font=("calibri",27),fill="Pink")
    
    #food
    x1=random.randint(130,1070)
    y1=random.randint(80,720)
    canvas.create_oval(x1,y1,x1+10,y1+10,fill="gold",tags="food")

    #snake
    snake=canvas.create_line(200,300,250,300,fill="red",width=5)





    collision()
    condition()
    
    
    root.mainloop()

    

game()