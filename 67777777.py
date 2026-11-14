import wrap,time,random
b1=random.randint(300,600)
b2=random.randint(600,900)
wrap.world.create_world(1100,300)
wrap.world.set_back_color(250,100,0)
wrap.add_sprite_dir('заяц')
wrap.sprite.add('бревно',b1,200,'brevno')
wrap.sprite.set_size(0,100,100)
wrap.sprite.add('zayac1',b1-250,200,'start')
wrap.sprite.set_size(1,50,100)
wrap.sprite.add('бревно',b2,200,'brevno')
wrap.sprite.set_size(2,100,100)
wrap.sprite.add('zayac2',b2-150,200,'start')
wrap.sprite.set_size(3,50,100)
wrap.sprite.add_text('на старт ',200,100,text_color=[30,250,100])

time.sleep(1)

wrap.sprite.hide(4)
wrap.sprite.add_text('внимание',200,100,text_color=[30,250,100])
time.sleep(1.5)
wrap.sprite.hide(5)
wrap.sprite.add_text('марш',200,100,text_color=[30,250,100])
time.sleep(1)
wrap.sprite.hide(6)
time.sleep(0.5)
wrap.sprite.set_costume(1,'beg2')
wrap.actions.move_to(1,b1-200,200)

time.sleep(1)
wrap.sprite.set_costume(1,'beg1')
wrap.actions.move_to(1,b1-110,200)

time.sleep(1)
wrap.actions.move_to(1,b1+10,100)

time.sleep(1)
wrap.sprite.set_costume(1,'beg2')
wrap.actions.move_to(1,b1+100,200)

time.sleep(1)
wrap.sprite.set_costume(1,'beg1')
wrap.actions.move_to(1,b2-200,200)

wrap.sprite.set_costume(3,'beg1')
wrap.sprite.set_costume(1,'finish')
wrap.actions.move_to(3,b2-100,200)

wrap.actions.move_to(3,b2+10,100)

wrap.sprite.set_costume(3,'beg2')

wrap.actions.move_to(3,b2+200,200)


















































































