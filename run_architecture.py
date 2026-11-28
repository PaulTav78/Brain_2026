from A_init_heavy import *



set_classic_mode()
speed(400)#vitesse a 400
straight(500, True)#part de la mission
module_motor_right.run_time(-300, 1000)#ouvre la trape
speed(50)
straight(-50)
module_motor_right.run_time(427, 1000)#releve
straight(30, True)
print("recule")
module_motor_right.run_time(427, 1000)#releve
wait(500)
speed(50)#retour
straight(-100, True)
speed(1000)
straight(-400, True)