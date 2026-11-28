from A_init_heavy import *

wall_homing()
speed(400)
straight(350)
set_precision_mode()
speed(400)
turn(45)
straight(399)
turn(-43)
#est placé devant la mission
module_motor_right.run_time(1000, 900)
straight(80, True)
module_motor_right.run_time(-1000, 900)
straight(-40, True)
module_motor_right.run_time(1000, 900)
speed(1000)
drive_base.use_gyro(False)
#baisse la branche
straight(130)#fonce sur la mission
straight(-65)#recule de la mission
drive_base.use_gyro(True)
turn(-130)#s'orriente bien
straight_motor_right(-500, 1000, -200, 100)
module_motor_left.run_angle(1000, 200)#baisse le bras gauche
turn(50)
straight(-350)
speed(100)
turn(-55) 
speed(100)
straight(-75, True)
module_motor_left.run_time(-1000, 600)#leve le bras
straight(-150, True)
straight(50)
turn(90)
set_fast_mode()
straight(-900)
straight_motor_left(-900, 1000, 100)