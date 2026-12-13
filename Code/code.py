from Settings import *
class Pulse:
    def __init__(self,px,py,initial_size,final_size,initial_thickness,final_thickness,color,speed):
        self.px = px
        self.py = py
        self.initial_thickness = initial_thickness
        self.final_thickness = final_thickness
        self.initial_size = initial_size
        self.final_size = final_size
        self.color = color
        self.speed = speed
        self.radius = initial_size
        self.thickness = initial_thickness
    def draw_pulse(self):
        draw_circle_lines_ex(Vector2(int(self.px),int(self.py)),self.radius,self.thickness,self.color)
        self.radius = lerp(self.radius,self.final_size,self.speed*dt)
        self.thickness = lerp(self.thickness,self.final_thickness,self.speed*dt)

    def remove_pulse(self):
        if math.ceil(self.radius) == self.final_size or math.floor(self.radius) == int(self.final_size):
            return True
    def pulse_hit_box(self,collider):
        if check_collision_circle_rec(Vector2(self.px,self.py),self.radius,collider):
            return True
class Sprite:
    def __init__(self,texture,px,py,width,height,scale_x,scale_y,rotation,color):
        self.texture = texture
        self.px = px
        self.py = py
        self.width = width
        self.height = height
        self.scale_x = scale_x
        self.scale_y = scale_y
        self.rotation = rotation
        self.color = color
        self.y_sort = Vector2(scale_x/2,scale_y)
        self.source = Rectangle(0,0,self.width,self.height)
        self.dest = Rectangle(self.px,self.py,self.scale_x,self.scale_y)
        self.origin = Vector2(self.scale_x/2,self.scale_y/2)
        self.wave_frame = 0
    def Draw(self):
        draw_texture_pro(self.texture,self.source,self.dest,self.origin,self.rotation,self.color)
    def Update(self):
        self.source = Rectangle(0,0,self.width,self.height)
        self.dest = Rectangle(self.px,self.py,self.scale_x,self.scale_y)
        self.origin = Vector2(self.scale_x/2,self.scale_y/2)
class Player(Sprite):
    def __init__(self, texture, px, py, width, height, scale_x,scale_y, rotation, color,speed,health):
        super().__init__(texture, px, py, width, height, scale_x,scale_y, rotation, color)
        self.speed = speed
        self.direction = Vector2()
        self.velocity = Vector2()
        self.health = health
    def move(self):
        self.direction.x = is_key_down(rl.KEY_D)- is_key_down(rl.KEY_A)
        self.direction.y = is_key_down(rl.KEY_S)- is_key_down(rl.KEY_W)
        self.direction = vector2_normalize(self.direction)
        self.px += self.direction.x*self.speed
        self.py += self.direction.y*self.speed
        self.source = Rectangle(0,0,self.width,self.height)
        self.dest = Rectangle(self.px,self.py,self.scale_x,self.scale_y)
        self.origin = Vector2(self.scale_x/2,self.scale_y/2)
    def check_texture_type(self):
        if self.direction.x != 0 or self.direction.y !=0:
            return True
    def check_hit(self):
        for enemy in enemys:
            if check_collision_circle_rec(Vector2(self.px,self.py),20,enemy.collider):
                self.health -= enemy.damage
                camera.zoom = random.uniform(0.4,0.5)
                pulses.append(Pulse(self.px,self.py,10,200,50,1,WHITE,600*dt))
                pulses.append(Pulse(self.px,self.py,200,10,1,50,RED,600*dt))
                enemys.remove(enemy)
class Enemy(Sprite):
    def __init__(self, texture, px, py, width, height, scale_x, scale_y, rotation, color,health,damage,type,speed):
        super().__init__(texture, px, py, width, height, scale_x, scale_y, rotation, color)
        self.health = health
        self.damage = damage
        self.speed = speed
        self.type = type
        self.wave_speed = random.uniform(0.05,0.3)
        self.collider = Rectangle(self.px,self.py,self.scale_x,self.scale_y)
    def move(self,final_position):
        final_position.x += random.randrange(-200,200)
        final_position.y += random.randrange(-200,200)
        final_position.x -= self.px
        final_position.y -=self.py
        final_position = vector2_normalize(final_position)
        self.px += final_position.x*dt*self.speed
        self.py += final_position.y*dt*self.speed
    def colliding(self,rec1):
        self.collider = Rectangle(self.px-self.scale_x/4,self.py-self.scale_y/4,self.scale_x/2,self.scale_y/2)
        if check_collision_recs(rec1,self.collider):
            pass
        draw_rectangle_rec(self.collider,BLACK)
    def take_damage(self):
        for bullet in bullets:
            if check_collision_circle_rec(Vector2(bullet.px,bullet.py),30,self.collider):
                bullet.alive = False
                self.health -= bullet.damage
    def die(self):
        if self.health <= 0:
            return True
class Bullet(Sprite):
    def __init__(self, texture, px, py, width, height, scale_x, scale_y, rotation, color,speed,damage,direction,wave_speed):
        super().__init__(texture, px, py, width, height, scale_x, scale_y, rotation, color)
        self.direction = direction
        self.speed = speed
        self.damage = damage
        self.wave_speed = wave_speed
        self.alive = True
    def Fly(self):
        self.direction = vector2_normalize(self.direction)
        self.px += self.direction.x*self.speed
        self.py += self.direction.y *self.speed
    def rotate(self,Rotation_speed):
        self.rotation +=Rotation_speed*dt
    def Remove_offscreen(self):
        if not check_collision_circles(Vector2(player.px,player.py),bullet_range,Vector2(self.px,self.py),2):
            pulses.append(Pulse(self.px,self.py,random.randrange(30,100),random.randrange(0,100),random.randrange(30,100),0,random.choice([BLACK,WHITE]),300*dt))
            return True
    def Remove_bullet(self):
        if self.alive == False:
            pulses.append(Pulse(self.px,self.py,random.randrange(30,100),random.randrange(0,100),random.randrange(30,100),0,random.choice([BLACK,WHITE]),300*dt))
            return True
class Xp(Sprite):
    pass



def shoot():
    if is_mouse_button_down(rl.MOUSE_BUTTON_LEFT):
        bullets.append(Bullet(bean,player.px+random.randrange(-bullet_spread,bullet_spread)+vector2_normalize(mp_rotation).x*70,
                              player.py+random.randrange(-bullet_spread,bullet_spread)+vector2_normalize(mp_rotation).y*70,
                              bean.width,bean.height,40,40,random.randrange(0,361),Color(255,255,255,255),500*dt,bullet_damage,mp_rotation,random.randrange(1,40)))
        player.px -= vector2_normalize(mp_rotation).x*5
        player.py -= vector2_normalize(mp_rotation).y*5
        return True
def draw_map(map,scale):
    for sets in map:
        draw_texture_ex(list_textures[int(sets[2])],Vector2(int(sets[0]*scale),int(sets[1]*scale)),0,scale,WHITE)
def render_map(map,width,height,texture=None):
    """renders the map: place after all your textures are loaded||
        type=set (x, y, texture.index)"""
    texture = load_render_texture(width,height)
    begin_texture_mode(texture)
    clear_background(BLANK)
    draw_map(map,1)
    end_texture_mode()
    map = texture
    return map
def draw_full_rendered_texture_origin(texture,width,height,px,py,scale):
    """Draws With: origin in the middle, texture auto flipped,scaled"""
    draw_texture_pro(texture,Rectangle(0,0,width,-height),Rectangle(0,0,width*scale,height*scale),Vector2(0,0),0,WHITE)
def slow_down(slow_amount,time_frames):
    global dt
    global slow_frame
    dt /= slow_amount
    slow_frame +=1
    if slow_frame >= time_frames:
        dt *= slow_amount
        return True


dt = 0.001
camera_zoom = 0.8


#==================================INIT_WINDOW=================================
turtle_idle = []
turtle_run = []
bullets = []
pulses = []

frame = 0
init_window(SW,SH,GAME_NAME)
for i in range(9):
    turtle_idle.append(load_texture((join("Textures",f"TurtleIdleAnimation{i+1}.png"))))
for i in range(2):
    turtle_run.append(load_texture((join("Textures",f"TurtleRunningAnimation{i+1}.png"))))
bean = load_texture((join("Textures","CoffeeBean.png")))
gun = load_texture((join("Textures","MicroJamGunSprite.png")))
coffee_cup = load_texture((join("Textures","CoffeeCup.png")))
list_textures = [load_texture((join(paths))) for paths in path]
Background = render_map(Background,SW,SH)
crosshair_texture = load_texture(((join("Textures","Crosshair.png"))))
heart = load_texture((join("Textures","CoffeeHeart.png")))
dt = get_frame_time()
set_target_fps(60)
#============================INIT WINOW ---------===============================
#================================================================================
        


frame = 0
def sin_wave(amplitude,height,speed):
    return amplitude*math.sin(frame/speed*dt)+height+amplitude
def cos_wave(amplitude,height,speed):
    return amplitude*math.cos(frame/speed*dt)+height+amplitude
    
amplitude = 20
starting_height = 100
#TEXTURES_LOADED ============================================================
player = Player(turtle_idle[0],0,0,turtle_idle[0].width,turtle_idle[0].height,player_scale,player_scale,0,WHITE,10*dt,player_max_health)
camera = Camera2D(Vector2(SW/2,SH/2),Vector2(player.px,player.py),0,camera_zoom)
crosshair = Sprite(crosshair_texture,get_mouse_position().x,get_mouse_position().y,crosshair_texture.width,crosshair_texture.height,100,100,0,WHITE)
gun_sprite = Sprite(gun,player.px,player.py,gun.width,gun.height*flip_gun_h,150,60,gun_rotation,WHITE)

enemys = []
for i in range(max_enemys):
    enemys.append(Enemy(turtle_idle[0],random.randrange(-1000,1000),random.randrange(-1000,1000),turtle_idle[0].width,turtle_idle[0].height,player_scale,player_scale,0,PURPLE,enemy_health,enemy_damage,"SPeedster",enemy_speed))


# background = Rectangle(-2000,-2000,4000,4000)
while not window_should_close():
    mp = get_mouse_position()
    mp_world = get_screen_to_world_2d(get_mouse_position(),camera)
    mp_rotation = Vector2(mp.x-SW/2,mp.y-SH/2)
    frame+=1
    crosshair.px = mp_world.x
    crosshair.py = mp_world.y
    player.scale_y = cos_wave(10,100,0.1)
    player.scale_x = sin_wave(10,100,0.1)
    if shoot():
        camera_zoom = lerp(camera_zoom,random.uniform(0.5,1.1),10*dt)
    else: 
        camera_zoom = 0.8
    camera.zoom = lerp(camera.zoom,camera_zoom,20*dt)
    dt = get_frame_time()
    begin_drawing()
    clear_background(BLACK)
    # draw_rectangle_gradient_ex(background,ORANGE,BLACK,BROWN,WHITE)
    draw_full_rendered_texture_origin(Background.texture,SW,SH,0,0,15)
    begin_mode_2d(camera)
    draw_circle_lines(int(player.px),int(player.py),bullet_range,WHITE)
    #OUTOF BOUNDS===========================
    



    if player.px >= 1000:
        player.px = 1000
    if player.py >= 1000:
        player.py = 1000
    if player.px <= -1000:
        player.px = -1000
    if player.py <= -1000:
        player.py = -1000
    draw_line_ex(Vector2(-1000,1000),Vector2(-1000,-1000),40,ORANGE)#left
    draw_line_ex(Vector2(-1000,1000),Vector2(1000,1000),40,ORANGE)#bottem
    draw_line_ex(Vector2(1000,-1000),Vector2(-1000,-1000),40,ORANGE) # top
    draw_line_ex(Vector2(1000,-1000),Vector2(1000,1000),40,ORANGE)#right

    #OUTOF BOUNDS===========================
    draw_rectangle(0,0,100,100,BLUE)
    for i,enemy in enumerate(enemys):
        enemy.colliding(Rectangle(10,10,10,10))
        enemy.Draw()
        enemy.move(Vector2(player.px+random.randrange(-100,100),player.py+random.randrange(-100,100)))
        enemy.Update()
        enemy.scale_y = cos_wave(10,100,enemy.wave_speed)
        enemy.scale_x = sin_wave(10,100,enemy.wave_speed)
        enemy.take_damage()
        if enemy.die():
            pulses.append(Pulse(enemy.px,enemy.py,10,300,90,0,enemy.color,200*dt))
            enemys.remove(enemy)


    if len(enemys) < max_enemys:
        #health, speed, damage, size, color,
        current_type = random.choice(enemy_type)
        if current_type == "Normal":
            enemys.append(Enemy(turtle_idle[0],random.randrange(-2000,2000),random.randrange(-2000,2000),
                                turtle_idle[0].width,turtle_idle[0].height,normal[3],normal[3],0,normal[4],normal[0],normal[2],current_type,normal[1]))
        elif current_type == "Tank":
            enemys.append(Enemy(turtle_idle[0],random.randrange(-2000,2000),random.randrange(-2000,2000),
                                turtle_idle[0].width,turtle_idle[0].height,Tank[3],Tank[3],0,Tank[4],Tank[0],Tank[2],current_type,Tank[1]))
        elif current_type == "Speedster":
            enemys.append(Enemy(turtle_idle[0],random.randrange(-2000,2000),random.randrange(-2000,2000),
                                turtle_idle[0].width,turtle_idle[0].height,Speedster[3],Speedster[3],0,Speedster[4],Speedster[0],Speedster[2],current_type,Speedster[1]))
    player.speed = dt*300
    player.move()
    gun_sprite.px = player.px
    gun_sprite.py = player.py+10
    camera.target.x = lerp(camera.target.x,player.px,4*dt)
    camera.target.y = lerp(camera.target.y,player.py,4*dt)
    for projectile in bullets:
        projectile.Draw()
        projectile.Update()
        projectile.Fly()
        projectile.rotate(50)
        projectile.scale_x = sin_wave(10,100,projectile.wave_speed)
        projectile.scale_y = sin_wave(10,100,projectile.wave_speed)
        if projectile.Remove_offscreen() or projectile.Remove_bullet():
            bullets.remove(projectile)
            camera.zoom = random.uniform(0.7,0.8)
    for pul in pulses:
        pul.draw_pulse()
        if pul.remove_pulse():
            pulses.remove(pul)
    if is_mouse_button_down(rl.MOUSE_BUTTON_LEFT):
        crosshair.scale_x = lerp(crosshair.scale_x,30,10*dt)
        crosshair.scale_y = lerp(crosshair.scale_y,30,10*dt)
    else:
        crosshair.scale_x = lerp(crosshair.scale_x,100,10*dt)
        crosshair.scale_y = lerp(crosshair.scale_y,100,10*dt)
    player.Draw()
    gun_sprite.Update()
    gun_sprite.rotation = math.degrees(vector2_angle(Vector2(SW/2,SH/2),Vector2(mp_rotation.x,mp_rotation.y)))+37
    if gun_sprite.rotation > 90 or gun_sprite.rotation <-90:
        flip_gun_h = -1
    else:
        flip_gun_h =1
    gun_sprite.height = gun.height*flip_gun_h
    gun_sprite.Draw()
    player.check_hit()
    crosshair.Draw()
    crosshair.Update()
    print(player.health)
    end_mode_2d()
    draw_rectangle_gradient_ex(Rectangle(17,17,player.health,125),BLACK,PURPLE,ORANGE,WHITE)
    end_drawing()