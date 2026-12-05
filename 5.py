
import wrap,time,random,math

x=random.randint(1,900)
y=random.randint(90,550)
wrap.world.create_world(650,650,0,40)
mario=wrap.sprite.add("mario-1-big",50,50,"stand")
monetka=wrap.sprite.add("mario-items", x, y, "coin",False )
x=wrap.sprite.get_x(monetka)

y=wrap.sprite.get_y(monetka)

wrap.actions.set_angle_to_point(mario, x, y)

g=math.dist([50,50],[x,y])
r=int(g)
o=str(r)
wrap.sprite.add_text(o,80,50,text_color=[123,65,67])


q1=input("угадайте х MOHETKИ")
c=int(q1)

q2=input("угадайте Y MOHETKИ")
u=int(q2)
wrap.actions.move_to(mario,c,u)


x=wrap.sprite.get_x(monetka)

y=wrap.sprite.get_y(monetka)

wrap.actions.set_angle_to_point(mario, x, y)

g=math.dist([c,u],[x,y])
r=int(g)
o=str(r)
wrap.sprite.add_text(o,c,u-50,text_color=[123,65,67])
q1=input("угадайте х MOHETKИ")
c=int(q1)

q2=input("угадайте Y MOHETKИ")
u=int(q2)
wrap.actions.move_to(mario,c,u)
wrap.sprite.show(monetka)







