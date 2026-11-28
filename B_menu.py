from C_menu_libs import show_menu, store_number

NB_ITEMS = 7
selected = show_menu(nb_items=NB_ITEMS)


# Based on the selection, run a program.
if selected == "1":
    from run_drone import *
if selected == "2":
    from run_graine import * 
if selected == "3":
    from run_arbre import *
if selected == "4":
    from run_key import *
if selected == "5":
    from run_architecture import *
store_number(int(selected) % NB_ITEMS) # code du menu, ne pas enlever