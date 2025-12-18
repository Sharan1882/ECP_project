import serial.tools.list_ports
import serial
import time
from pynput.keyboard import Key, Controller

#check avilable ports
ports = serial.tools.list_ports.comports()
li_port=[]
for port, desc, hwid in sorted(ports):
    li_port.append(port)

#key board
keyboard = Controller()

def convert(un):
    uns=str(un)
    una=uns.split("'")
    pw=una[1].split("\\r")
    return pw[0]

def key_tab(n):
    for x in n:
        keyboard.tap(x)

co=0
ct=0
def func1(x):
    global co
    global ct

    if x=="A":
        keyboard.press(Key.cmd)
        keyboard.press(Key.alt_l)
        keyboard.tap('d')
        keyboard.release(Key.alt_l)
        keyboard.release(Key.cmd)

    elif x=="B":
        keyboard.tap(Key.cmd)

    elif x=="C":
        #display            
        keyboard.press(Key.cmd)
        keyboard.tap('d')
        keyboard.release(Key.cmd)
        pass
    elif x=="D":
        if ct==0:
            keyboard.press(Key.alt_l)
            keyboard.tap(Key.tab)
            ct=1
        else:
            keyboard.release(Key.alt_l)
            ct=0
    
    
    elif "CONT" in x.split('-'):
        c=x.split('-')
        if c[-1]=='HIGH':
            if co==6:
                keyboard.tap(Key.right)
                co=0
            pass
        else:
            if co==6:
                keyboard.tap(Key.left)
                co=0            
            pass
        co+=1
        print(co)

    # else:
    #     print("Code Not found")

def func2(x):
    if x=="A":
        keyboard.tap(Key.media_previous)

    elif x=="B":
        keyboard.tap(Key.media_play_pause)

    elif x=="C":
        keyboard.tap(Key.media_next)
        pass
    elif x=="D":
        keyboard.tap(Key.media_volume_mute)
    
    elif "CONT" in x.split('-'):
        c=x.split('-')
        if c[-1]=='HIGH':
            keyboard.tap(Key.media_volume_up)
            keyboard.tap(Key.media_volume_up)
        else:
            keyboard.tap(Key.media_volume_down)
            keyboard.tap(Key.media_volume_down)

    # else:
    #     print("Code Not found")

#====================main===============================
if len(li_port)>0:
    arduino = serial.Serial(li_port[-1], 9600, timeout=.1)
    print(arduino)
    sw="SW-0"
    while True:
        
        try:
            data = arduino.readline()#[:-2] 
        except:
            print("Connection lost...!")
            break
        if data:
            x=str(convert(data))
            print(x)#SW-0
            sp=x.split('-')
            if "SW" in sp:
                sw=x

            if sw=="SW-0":
                func1(x)
            else:
                func2(x)

else:
    print("NO Ports Fount")
