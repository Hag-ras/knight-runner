class Hero:
    def __init__(self, actor, images, fps):
        self.actor = actor
        self.images = images
        self.fps = fps
        self.frame = 0
        self.counter = 0
        
    def animate(self):
        self.counter += 1
        if self.counter >= 60 // self.fps:
            self.counter = 0
            self.frame = (self.frame + 1) % len(self.images)
            self.actor.image = self.images[self.frame]
    
    def draw(self):
        self.actor.draw()
    
    @property
    def x(self):
        return self.actor.x
    
    @x.setter
    def x(self, value):
        self.actor.x = value
    
    @property
    def y(self):
        return self.actor.y
    
    @y.setter
    def y(self, value):
        self.actor.y = value
    
    @property
    def pos(self):
        return (self.actor.x, self.actor.y)
    
    @pos.setter
    def pos(self, value):
        self.actor.x, self.actor.y = value