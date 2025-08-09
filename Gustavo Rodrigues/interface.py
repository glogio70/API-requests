import turtle

tela = Screen()
tela.title("Meu primeiro python com tela")
tela.setup(width=1000, height=800)
tela.bgcolor("white")

tiburcio = Turtle()
tiburcio.shape("turtle")
tiburcio.color("royalblue")

#Rane
# for i in range(5):
#     tiburcio.forward(100)
#     tiburcio.left(90)

#Triangulo
# lados = 10
# size = 50
# colors = [""]
# for i in range(lados):
#     tiburcio.forward(size)
#     tiburcio.left(360/lados)


lados_star = 10
size = 50
for i in range(5):
    tiburcio.forward(size)
    tiburcio.right(360/lados_star)







# Mantêm a tela aberta até que seja clicada
#tela.exitonclick()
tela.mainloop()
