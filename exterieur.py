from graphics import *
import time

FPS = 300
DPF = 1/FPS
TIME_UNTIL_FPS_AVERAGE = 1.0

chrono_loop = "chrono_loop"

def millis_to_second(millis):
    return millis*(10**-3)

def step(cercle,delta_time):
    if cercle[0] > 480:
        cercle[0] = cercle[0] % 480
    else:
        cercle[0] += delta_time * 300

    affiche_cercle_plein(cercle,10,bleu)

def moyenne_array(array):
    return sum(array)/len(array)

def min_array(array):
    mini = array[0]
    for i in range(1,len(array)):
        mini = min(mini, array[i])
    return mini

def frame_handling(act_time,TUFA_last_refresh,delta_time,last_chronos_time,frames,frame_array,displayed_frame_array):
    act_time = millis_to_second(lire_chrono(chrono_loop))
    if act_time - TUFA_last_refresh > TIME_UNTIL_FPS_AVERAGE:
        displayed_frame_array = frame_array.copy()
        TUFA_last_refresh = act_time
        frame_array.clear()
    time.sleep(max(DPF - (act_time - last_chronos_time),0))
    delta_time = act_time - last_chronos_time
    last_chronos_time = act_time
    print("DeltaTime : ", delta_time)
    if len(frame_array) >= FPS:
        frame_array.pop(0)
    frame_array.append(1/delta_time)
    frames += 1
    affiche_tout()

    return (act_time,TUFA_last_refresh,delta_time,last_chronos_time,frames,frame_array,displayed_frame_array)


def main():
    init_fenetre(480,400,"Fenêtre de Test")

    init_chrono(chrono_loop)
    lance_chrono(chrono_loop)

    delta_time = 0.01
    last_chronos_time = 0
    frames = 0
    act_time = 0
    frame_array = [0]
    displayed_frame_array = [0]
    TUFA_last_refresh = 0
    affiche_auto_off()

    cercle = [0,200]

    while pas_echap():
        # Code Ici
        remplir_fenetre(blanc)
        step(cercle,delta_time)
        affiche_texte(f"FPS : {round(1/delta_time)}/{FPS}",(0,22),rouge,20)
        affiche_texte(f"FPS Avg: {round(moyenne_array(displayed_frame_array),1)} - 0.1% Low : {min_array(displayed_frame_array)} - Frames : {frames}",(0,0),rouge,20)
        # Gestion de la framerate

        (act_time,TUFA_last_refresh,delta_time,last_chronos_time,frames,frame_array,displayed_frame_array) = frame_handling(act_time,TUFA_last_refresh,delta_time,last_chronos_time,frames,frame_array,displayed_frame_array)







main()

