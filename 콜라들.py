import turtle

부르르콜라=turtle.Screen()
대영제국=1
def 북한(x,y):
    코카콜라.right(90)
def 남한(x,y):
    global 대영제국
    if 대영제국 == 1: 
        대영제국 = 10
        펩시.shapesize(대영제국)
    if 대영제국 == 10:
        대영제국=1
        펩시.shapesize(대영제국)

코카콜라=turtle.Turtle()
코카콜라.shape('turtle')
코카콜라.color('orange')
코카콜라.forward(500)
코카콜라.onclick(북한)

펩시=turtle.Turtle()
펩시.shape('turtle')
펩시.color('black')
펩시.forward(50)
펩시.onclick(남한)


닥터페퍼=turtle.Turtle()
닥터페퍼.shape('turtle')
닥터페퍼.color('brown')
닥터페퍼.forward(30)


부르르콜라.listen()

turtle.done()
