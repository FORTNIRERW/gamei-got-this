from Settings import *





class Wall:
    def __init__(self,px,py,width,height):
        self.px = px
        self.py = py
        self.width = width
        self.height = height






init_window(SW,SH,GAME_NAME)




px = 0
py = 0
width = 100
height = 100
collision_type = "o"
Speed = Vector2(4,4)
wall = Rectangle(400,400,100,100)
set_target_fps(60)
while not window_should_close():
    PLAYER_HITBOX = Rectangle(int(px),int(py),width,height)
    direction = Vector2()
    direction.x = is_key_down(rl.KEY_D)- is_key_down(rl.KEY_A)
    direction.y = is_key_down(rl.KEY_S)- is_key_down(rl.KEY_W)
    direction = vector2_normalize(direction)
    px += direction.x*Speed.x
    py += direction.y*Speed.y
    collision_rec = get_collision_rec(PLAYER_HITBOX,wall)
    begin_drawing()
    clear_background(RAYWHITE)
    draw_rectangle_rec(PLAYER_HITBOX,BLACK)
    draw_rectangle_rec(wall,GREEN)
    draw_rectangle_rec(collision_rec,RED)
    if is_key_down(rl.KEY_G):
        wall.x +=1
    elif is_key_down(rl.KEY_H):
        wall.x -=1
    if check_collision_recs(PLAYER_HITBOX,wall):
        if collision_rec.height<collision_rec.width:
            collision_type = "V"
            if py < wall.y:
                py -= collision_rec.height
            elif py > wall.y:
                py += collision_rec.height
        elif collision_rec.height > collision_rec.width:
            collision_type = "H"
            if px < wall.x:
                px -= collision_rec.width
            elif px > wall.x:
                px += collision_rec.width
                

    end_mode_2d()
    end_drawing()