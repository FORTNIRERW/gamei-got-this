from Settings import *

class Timer:
    def __init__(self,TimeSeconds:float):
        self.time = TimeSeconds
        self.origin = TimeSeconds
    def Start_Timer_Repeat(self):
        """if time == 0 it returns True && it resets the time
            back to original time"""
        self.time -= 1*dt
        if self.time <= 0:
            self.__setattr__("time",self.origin)
            return True
    def Start_Timer(self):
        """Starts a timer"""
        
dt = 0.1
timer:Timer = Timer(2)
init_window(720,720,"Timer")
while not window_should_close():
    dt = get_frame_time()
    begin_drawing()
    timer.Start_Timer()

    clear_background(RAYWHITE)
    end_drawing()


# i want to be able to create a timer that runs independently and can have different values
# tbh i think i need a class for this
# i want there it to be easy to use
# it needs to be like wait time and its in seconds 
# i want you to be able to put things like 0.1
# the time must be in seconds