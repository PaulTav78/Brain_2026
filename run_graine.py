from A_init_heavy import *


wall_homing()
speed(500)
curve(270, 45)
straight(210, True)
module_motor_left.run_angle(1000, 470)
speed(1000)
straight(-500, True)