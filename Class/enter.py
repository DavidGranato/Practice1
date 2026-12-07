score = 1

def key_press():

    global score

    _ = input()

    score = score*2

while True:

    key_press()

    print("Score:", score, end="") 