from Settings import *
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
class Card(Sprite):
    def __init__(self, texture, px, py, width, height, scale_x, scale_y, rotation, color):
        super().__init__(texture, px, py, width, height, scale_x, scale_y, rotation, color)
dt = 0.01


cards = 10

init_window(SW,SH,GAME_NAME)
load_texture((join("Textures","Card_Upgrade.png")))
load_texture((join("Textures","Card_Upgrade1.png")))

while not window_should_close():
    dt = get_frame_time()
    begin_drawing()
    clear_background(RAYWHITE)






    end_drawing()