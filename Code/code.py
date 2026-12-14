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
        if math.ceil(self.radius) == self.final_size or math.floor(self.radius) == int(self.final_size) or self.radius >= 1000000:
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
                pulses.append(Pulse(self.px,self.py,10,200,50,1,WHITE,6))
                pulses.append(Pulse(self.px,self.py,200,10,1,50,RED,6))
                set_sound_pitch(take_damage,random.uniform(0.8,1.2))
                play_sound(take_damage)
                enemys.remove(enemy)
class Enemy(Sprite):
    def __init__(self, texture, px, py, width, height, scale_x, scale_y, rotation, color,health,damage,type,speed,size):
        super().__init__(texture, px, py, width, height, scale_x, scale_y, rotation, color)
        self.health = health
        self.damage = damage
        self.speed = speed
        self.type = type
        self.size = size
        self.wave_speed = random.uniform(0.05,0.3)
        self.collider = Rectangle(self.px,self.py,self.scale_x,self.scale_y)
    def move(self,final_position):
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
                text.append(Text(f"{bullet.damage}",50,enemy.px-50+random.randrange(-100,100),enemy.py+random.randrange(-100,100),enemy.color[0],enemy.color[1],enemy.color[2],custom_font,10,1000,1))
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
            pulses.append(Pulse(self.px,self.py,random.randrange(30,100),random.randrange(0,100),random.randrange(30,100),0,random.choice([BLACK,WHITE]),6))
            return True
    def Remove_bullet(self):
        if self.alive == False:
            pulses.append(Pulse(self.px,self.py,random.randrange(30,100),random.randrange(0,100),random.randrange(30,100),0,random.choice([BLACK,WHITE]),6))
            play_sound(hit)
            return True
class Xp(Sprite):
    def __init__(self, texture, px, py, width, height, scale_x, scale_y, rotation, color,xp_amount,PlayerPosition):
        super().__init__(texture, px, py, width, height, scale_x, scale_y, rotation, color)
        self.xp_amount = xp_amount
        self.PlayerPosition = PlayerPosition
        self.frame = 0
    def Fly(self,PlayerPosition):
        self.frame +=1*dt
        self.distance = abs(self.px-self.PlayerPosition.x)+abs(self.py-self.PlayerPosition.y)
        if self.frame >= 0.5:
            self.frame = 0
        self.PlayerPosition = PlayerPosition
        if self.distance <xp_float_distance:
            self.px = lerp(self.px,self.PlayerPosition.x,orb_speed*dt)
            self.py = lerp(self.py,self.PlayerPosition.y,orb_speed*dt)
    def check_player(self):
        global player_xp
        if self.distance < xp_pickup_distance:
            player_xp +=self.xp_amount
            return True
class Cooldown:
    def __init__(self,time_sec):
        self.time = time_sec
        self.frame = 0
        self.frames_to_go = self.time
        self.started = False
        self.ended = False
    def Start_timer(self):
        self.started = True
        self.frame +=1*dt
        if self.frame >= self.frames_to_go:
            self.ended = True
            return True
    def End_timer(self):
        self.ended = True
    def Reset_timer(self):
        self.started = False
        self.frame = 0
        self.ended = False
class Blade:
    def __init__(self,px,py,width,height,rotation,color,texture,speed):
        self.px = px
        self.py = py
        self.width = width
        self.height = height
        self.rotation = rotation 
        self.rotation_original = rotation
        self.color = color
        self.texture = texture
        self.changing = False
        self.speed = speed
        self.x = 0
        
        self.sin = random.choice(["sin1","cos1","sin2","cos2"])
        self.distance = Vector2(abs(self.px))
        self.source = Rectangle(0,0,self.width,self.height) # here the source starts at 0,0 it is a local position
        self.dest = Rectangle(self.px,self.py,self.width*3,self.height*3) # here we say it should be drawn global position
        self.origin = Vector2((self.height*3)/2,(self.width*3)/2)#setting origin to the middle of the texsture
        self.interacting = False
        self.colliding = False
    def draw_grass(self):
        draw_texture_pro(self.texture,self.source,self.dest,self.origin,self.rotation,self.color)
    def wind_effect(self):
        
        self.x +=0.1
        if self.sin == "sin1":
            self.rotation += math.sin(self.x)
        if self.sin == "cos1":
            self.rotation += math.cos(self.x)
        if self.sin == "sin2":
            self.rotation += math.sin(-self.x)
        if self.sin == "cos2":
            self.rotation += math.cos(self.x)
class Text:
    def __init__(self,text,size,posx,posy,r,g,b,font,spacing,time,slowness):
        self.text = text
        self.size = size
        self.posx = posx
        self.posy = posy
        self.r = r        
        self.g = g
        self.b = b
        self.font = font
        self.spacing = spacing
        self.frame = 0
        self.time = time
        self.slowness = slowness
        self.opacity = 255
        self.color = Color(self.r,self.g,self.b,self.opacity)
    def reset(self,posx,posy):
        self.frame = 0
        self.posy = posy
        self.posx = posx
    def FloatTextex(self):
        if self.frame <= self.time:
            draw_text_ex(self.font,str(self.text),Vector2(self.posx,self.posy),self.size,self.spacing,self.color)
        
        else:
            return
        if self.opacity <=1:
            self.opacity = 0
        self.color = Color(self.r,self.g,self.b,self.opacity)
        self.frame +=1
        if self.frame % self.slowness ==0:
            self.opacity -=5
            self.posy -= int(5)
class GameMode(Enum):
    Round = auto
    Upgrades = auto
    Menu = auto
    Restart = auto
Gamemode = GameMode.Round
current_grass_background_frame = 0


def shoot():
    if is_mouse_button_down(rl.MOUSE_BUTTON_LEFT):
        for i in range(num_bullets_per_shot):
            bullets.append(Bullet(bean,player.px+random.randrange(-bullet_spread,bullet_spread)+vector2_normalize(mp_rotation).x*70,
                                player.py+random.randrange(-bullet_spread,bullet_spread)+vector2_normalize(mp_rotation).y*70,
                                bean.width,bean.height,40,40,random.randrange(0,361),Color(255,255,255,255),bullet_speed*dt,bullet_damage,mp_rotation,random.randrange(1,40)))
            player.px -= vector2_normalize(mp_rotation).x*bullet_recoil
            player.py -= vector2_normalize(mp_rotation).y*bullet_recoil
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
    draw_texture_pro(texture,Rectangle(0,0,width,-height),Rectangle(px,py,width*scale,height*scale),Vector2(px,py),0,WHITE)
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
xp_orbs = []
text = []
grass_baked_animation = []
frame = 0
init_window(SW,SH,GAME_NAME)
blade1 = load_texture((join("Textures","BladeGameJam1.png")))
blade2 = load_texture((join("Textures","BladeGameJam2.png")))
blade3 = load_texture((join("Textures","BladeGameJam3.png")))
grassi = [Blade(random.randrange(-1000,1000),random.randrange(-1000,1000),blade1.width,blade1.height,random.randrange(-20,20),WHITE,random.choice([blade1,blade2,blade3]),1) for i in range(1000)] # lil comprehension
for i in range(frames_in_grass_animation):
    grass = load_render_texture(1000,1000)
    begin_texture_mode(grass)
    clear_background(BLANK)
    [blades.draw_grass() for blades in grassi]
    [blades.wind_effect() for blades in grassi]
    end_texture_mode()
    grass_baked_animation.append(grass)
grasses = []

# this preloads the texture onto the screen

for i in range(9):
    turtle_idle.append(load_texture((join("Textures",f"TurtleIdleAnimation{i+1}.png"))))
for i in range(2):
    turtle_run.append(load_texture((join("Textures",f"TurtleRunningAnimation{i+1}.png"))))
bean = load_texture((join("Textures","Bullet.png")))
gun = load_texture((join("Textures","MicroJamGunSprite.png")))
coffee_cup = load_texture((join("Textures","CoffeeCup.png")))
list_textures = [load_texture((join(paths))) for paths in path]
Background = render_map(Background,SW,SH)
Forground = render_map(Forground,300,300)
crosshair_texture = load_texture(((join("Textures","Crosshair.png"))))
heart = load_texture((join("Textures","CoffeeHeart.png")))
xp_texture = load_texture((join("Textures","XpOrb.png")))
custom_font = load_font((join("Textures","KiwiSoda.ttf")))
init_audio_device()



hit = load_sound((join("Textures","Hit.wav")))
xp_pickup = load_sound((join("Textures","PickupOrb.wav")))
shooting = load_sound((join("Textures","ShootSound.wav")))
dealing_damage = load_sound((join("Textures","KillEnemySound.wav")))
take_damage = load_sound((join("Textures","TakeDamage.wav")))
song = load_music_stream((join("Textures","RogueLikeSong.wav")))
set_music_volume(song,0.2)
set_master_volume(2)
set_sound_volume(take_damage,0.05)
set_sound_volume(hit,0.2)
set_sound_pitch(hit,1.5)
play_music_stream(song)
dt = get_frame_time()


#============================INIT WINOW ---------===============================
#================================================================================
set_target_fps(60)


frame = 0
def sin_wave(amplitude,height,speed):
    return amplitude*math.sin(frame/speed*dt)+height+amplitude
def cos_wave(amplitude,height,speed):
    return amplitude*math.cos(frame/speed*dt)+height+amplitude
    
amplitude = 20
starting_height = 100
#TEXTURES_LOADED ============================================================
player = Player(turtle_idle[0],0,0,turtle_idle[0].width,turtle_idle[0].height,player_scale,player_scale,0,WHITE,player_speed*dt,player_max_health)
camera = Camera2D(Vector2(SW/2,SH/2),Vector2(player.px,player.py),0,camera_zoom)
crosshair = Sprite(crosshair_texture,get_mouse_position().x,get_mouse_position().y,crosshair_texture.width,crosshair_texture.height,100,100,0,WHITE)
gun_sprite = Sprite(gun,player.px,player.py,gun.width,gun.height*FLIP_GUN_H,150,60,GUN_ROTATION,WHITE)
reload_timer = Cooldown(reload_time)
enemys = []
# for i in range(max_enemys):
#     enemys.append(Enemy(turtle_idle[0],random.randrange(-2000,2000),random.randrange(-2000,2000),turtle_idle[0].width,turtle_idle[0].height,normal[3],normal[3],0,normal[4],normal[0],normal[2],"Normal",normal[1],normal[3]))


# background = Rectangle(-2000,-2000,4000,4000)
while not window_should_close():
    update_music_stream(song)
    current_grass_background_frame += 100*dt
    if math.floor(current_grass_background_frame) >= frames_in_grass_animation:
        current_grass_background_frame = 0
    mp = get_mouse_position()
    mp_world = get_screen_to_world_2d(get_mouse_position(),camera)
    mp_rotation = Vector2(mp.x-SW/2,mp.y-SH/2)
    frame+=1
    crosshair.px = mp_world.x
    crosshair.py = mp_world.y
    player.scale_y = cos_wave(10,100,0.1)
    player.scale_x = sin_wave(10,100,0.1)
    if reload_timer.Start_timer():
        if shoot():
            camera_zoom = lerp(camera_zoom,random.uniform(0.5,1.1),10*dt)
            play_sound(shooting)
            set_sound_pitch(shooting,random.uniform(0.8,1.2))
            reload_timer.Reset_timer()
        else:
            camera_zoom = 0.8
    camera.zoom = lerp(camera.zoom,camera_zoom,20*dt)
    dt = get_frame_time()
    begin_drawing()
    clear_background(BLACK)
    draw_full_rendered_texture_origin(Background.texture,SW,SH,0,0,15)



    begin_mode_2d(camera)


    draw_rectangle_gradient_ex(Rectangle(-400,-400,800,800),DARKPURPLE,YELLOW,ORANGE,BLACK)
    draw_texture_ex(Forground.texture,Vector2(-1050,-1470),0,8.4,WHITE)
    draw_texture_rec(grass_baked_animation[math.floor(current_grass_background_frame)].texture,Rectangle(0,0,2000,-2000),Vector2(-1000,-1050),WHITE)
    # draw_circle_lines(int(player.px),int(player.py),bullet_range,WHITE)
    #OUTOF BOUNDS===========================



    if player.px >= 1000:
        player.px = 1000
    if player.py >= 1000:
        player.py = 1000
    if player.px <= -1000:
        player.px = -1000
    if player.py <= -1000:
        player.py = -1000

    #OUTOF BOUNDS===========================
    for xp in xp_orbs:
        xp.Draw()
        xp.Fly(Vector2(player.px,player.py))
        xp.Update()
        if xp.check_player():
            set_sound_pitch(xp_pickup,random.uniform(4,6))
            set_sound_pan(xp_pickup,1.5)
            play_sound(xp_pickup)
            pulses.append(Pulse(xp.px,xp.py,1,50,30,1,GREEN,500*dt))
            xp_orbs.remove(xp)
    for i,enemy in enumerate(enemys):
        enemy.colliding(Rectangle(10,10,10,10))
        enemy.Draw()
        enemy.move(Vector2(player.px+random.randrange(-100,100),player.py+random.randrange(-100,100)))
        enemy.Update()
        enemy.scale_y = cos_wave(10,enemy.size,enemy.wave_speed)
        enemy.scale_x = sin_wave(10,enemy.size,enemy.wave_speed)
        enemy.take_damage()
        if enemy.die():
            enemys_left -=1
            set_sound_pitch(dealing_damage,random.uniform(enemy.speed/150,enemy.speed/100))
            play_sound(dealing_damage)
            text.append(Text(random.choice(["Swabagoble","Okragon","Dablfart","Quziks","Muxiqu"]),50,enemy.px-50,enemy.py,enemy.color[0],enemy.color[1],enemy.color[2],custom_font,10,1000,1))
            pulses.append(Pulse(enemy.px,enemy.py,10,300,90,0,enemy.color,5))
            for i in range(random.randrange(3,10)*xp_multiplier):
                xp_orbs.append(Xp(xp_texture,enemy.px+random.randrange(-xp_spread,xp_spread),
                enemy.py+random.randrange(-xp_spread,xp_spread),
                xp_texture.width,xp_texture.height,xp_size,xp_size,random.randrange(0,361),WHITE,xp_per_orb,Vector2(player.px,player.py)))
            enemys.remove(enemy)

    if Gamemode == GameMode.Round:
        if len(enemys) < max_enemys and enemys_left >max_enemys-1:
            #health, speed, damage, size, color,
            current_type = random.choice(enemy_type)
            if current_type == "Normal":
                enemys.append(Enemy(turtle_idle[0],random.choice([-SW,SW]),random.choice([-SH,SH]),
                                    turtle_idle[0].width,turtle_idle[0].height,normal[3],normal[3],0,normal[4],normal[0],normal[2],current_type,normal[1],normal[3]))
            elif current_type == "Tank":
                enemys.append(Enemy(turtle_idle[0],random.choice([-SW,SW]),random.choice([-SH,SH]),
                                    turtle_idle[0].width,turtle_idle[0].height,Tank[3],Tank[3],0,Tank[4],Tank[0],Tank[2],current_type,Tank[1],Tank[3]))
            elif current_type == "Speedster":
                enemys.append(Enemy(turtle_idle[0],random.choice([-SW,SW]),random.choice([-SH,SH]),
                                    turtle_idle[0].width,turtle_idle[0].height,Speedster[3],Speedster[3],0,Speedster[4],Speedster[0],Speedster[2],current_type,Speedster[1],Speedster[3]))

    
    
    player.speed = dt*player_speed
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
        projectile.scale_x = sin_wave(10,bullet_size,projectile.wave_speed)
        projectile.scale_y = sin_wave(10,bullet_size,projectile.wave_speed)
        if projectile.Remove_bullet() or projectile.Remove_offscreen():
            if projectile.Remove_bullet(): 
                camera.zoom = random.uniform(0.7,0.8)
            bullets.remove(projectile)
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
    for words in text:
        words.FloatTextex()
        if words.opacity <=1:
            text.remove(words)
    player.check_hit()
    crosshair.Draw()
    crosshair.Update()
    end_mode_2d()
    #================================================================================================================================================================
    #================================================================================================================================================================
    #========================GUI=====================================================================================================================================


    draw_text_ex(custom_font,f"${player_xp}",Vector2(-20,text_y-10),xp_text_size+xp_text_size/4,1,BLACK)
    draw_text_ex(custom_font,f"${player_xp}",Vector2(0,text_y),xp_text_size,10,YELLOW)
    draw_text_ex(custom_font,f"{enemys_left} Enemys",Vector2(-20,text_y+100),xp_text_size+xp_text_size/4,1,BLACK)
    draw_text_ex(custom_font,f"{enemys_left} Enemys",Vector2(0,text_y+110),xp_text_size,10,YELLOW)
    draw_text_ex(custom_font,f"{player.health} Health",Vector2(-20,text_y+200),xp_text_size+xp_text_size/4,1,BLACK)
    draw_text_ex(custom_font,f"{player.health} Health",Vector2(0,text_y+210),xp_text_size,10,PURPLE)
    xp_text_size = sin_wave(20,50,0.5)
    text_y = cos_wave(30,2,0.5)

    #========================GUI=====================================================================================================================================
    #================================================================================================================================================================
    #================================================================================================================================================================

    if enemys_left <= 0:
        enemys_per_round +=5
        max_enemys +=3
        level +=1
        enemy_health_multiplier = 0.05*level
        enemy_damage_multiplier = 0.05*level
        xp_per_level = 100*level
        Speedster = (200*enemy_health_multiplier,400,20*enemy_damage_multiplier,100,ORANGE)
        normal = (400*enemy_health_multiplier,200,35*enemy_damage_multiplier,140,PURPLE)
        Tank = (600*enemy_health_multiplier,50,50*enemy_damage_multiplier,300,RED)
        Gamemode = GameMode.Upgrades
    # enemys_left = enemys_per_round
    end_drawing()