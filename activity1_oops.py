class fruit:

    def __init__(self, name, color):
        self.name = name
        self.color = color

    def intro(self):
        print("hello, i am", self.name)
    
    def __del__(self):
        print('destructor called, fruit deleted.')

apple = fruit("apple","red")
apple.intro()
obj = fruit()
del obj