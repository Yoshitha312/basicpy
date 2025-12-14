# inheritimg from another file class

from Inheritance1 import Animal

class Cat(Animal):
    def sounds(self):
        print("i sound as meow guess me")

C=Cat()
C.what()
C.sounds()
