from A_init_heavy import *
from pybricks.hubs import PrimeHub
from pybricks.tools import wait
#4
wall_homing()
speed(100)
set_classic_mode()
straight(550)
drive_base.curve(360, 45, then=Stop.BRAKE)
straight(50)
straight(-30, True)
#module_motor_right.run_time(-1000, 1000)
drive_base.curve(-435, 130, then=Stop.BRAKE)

