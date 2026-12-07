# bounce.py
#
# Exercise 1.5
rubberBallHeight = 100
decreasedHeight = 3/5

for i in range(10):
    rubberBallHeight *= decreasedHeight
    i+1
    print(i+1, "is", round(rubberBallHeight, 4))