import wrap,time,random
wrap.world.create_world(1000,650)
q1=wrap.sprite.add('pacman',random .randint(1,1000),random .randint(1,200),'player2')
w2=random .randint(1,20)+100
print(w2)
e3=wrap.sprite.add('pacman', random.randint(1, 1000), random.randint(250, 600), 'item_strawberry')
u=wrap.sprite.get_x(e3)
print(u)
y=wrap.sprite.get_y(e3)
print(y)
wrap.actions.move_to(q1,u,y)
wrap.actions.set_size(e3,0,0)





