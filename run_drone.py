from A_init_heavy import *
from pybricks.parameters import Button
from pybricks.tools import wait
#cailloux
speed(1000)
straight(340, True)
speed(1000)
straight(-350, True)

#drone
while Button.BLUETOOTH not in hub.buttons.pressed():
    wait(10)

speed(400)
straight(625, True)
set_precision_mode()
turn(-65)
speed(1000)
turn(70)
straight(-700)