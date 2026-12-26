import random
import numpy as np
import sys
import time
import os

def colored(r, g, b, text):
    return "\033[38;2;{};{};{}m{} \033[38;2;255;255;255m".format(r, g, b, text)

while True:
    #os.system('clear')
    print('__________________________________________________________')
    print('NEW TURN')
    a = 0
    spare = np.zeros(6)
    chosen = np.zeros(6)
    dice = [random.randint(1,6),random.randint(1,6),random.randint(1,6),random.randint(1,6),random.randint(1,6),random.randint(1,6)]
    print(' \u25A0 ', colored(255,255,0,'\u25A0'), colored(0,0,255,'\u25A0'), colored(0,255,0,'\u25A0'), colored(255,120,0,'\u25A0'), colored(128,0,128,'\u25A0'))
    print(dice)
    n = input('Which die do you choose? ["1" for white, "2" for yellow, etc., "reroll"]: ')
    
    while n != 'reroll' and  n != '1' and  n != '2' and  n != '3' and  n != '4' and  n != '5' and  n != '6':
        n = input('ERROR Which die do you choose? [1,2,3,4,5,6,rero1ll]: ')
    
    while n == 'reroll':
        dice=[random.randint(1,6),random.randint(1,6),random.randint(1,6),random.randint(1,6),random.randint(1,6),random.randint(1,6)]
        print(' \u25A0 ', colored(255,255,0,'\u25A0'), colored(0,0,255,'\u25A0'), colored(0,255,0,'\u25A0'), colored(255,120,0,'\u25A0'), colored(128,0,128,'\u25A0'))
        print(dice)
        n=input('Which die do you choose? [1,2,3,4,5,6,reroll]: ')
        while n != 'reroll' and  n != '1' and  n != '2' and  n != '3' and  n != '4' and  n != '5' and  n != '6':
            n = input('ERROR Which die do you choose? [1,2,3,4,5,6,reroll]: ')
    
    n1 = int(n)-1
    chosen[n1] = dice[n1]
    
    for j in range(0,6):
        if dice[j] < dice[n1]:
            spare[j] = dice[j]
            dice[j] = 0
    
    dice[n1] = 0
    
    if dice == [0,0,0,0,0,0]:
        print('')
        print('TURN END')
        print('Spare dice: ')
        print(' \u25A0 ', colored(255,255,0,'\u25A0'), colored(0,0,255,'\u25A0'), colored(0,255,0,'\u25A0'), colored(255,120,0,'\u25A0'), colored(128,0,128,'\u25A0'))
        print(spare)
        print('')
        print('Chosen dice: ')
        print(' \u25A0 ', colored(255,255,0,'\u25A0'), colored(0,0,255,'\u25A0'), colored(0,255,0,'\u25A0'), colored(255,120,0,'\u25A0'), colored(128,0,128,'\u25A0'))
        print(chosen)
        x = input('Press "enter" for next turn. Type "end" to finish: ')
        if x == '':
            a = a+1
        elif x == 'end':
            sys.exit()
    
    if a == 0:
        for j in range(0,6):
            if dice[j] != 0:
                dice[j] = random.randint(1,6)
        
        print(' \u25A0 ', colored(255,255,0,'\u25A0'), colored(0,0,255,'\u25A0'), colored(0,255,0,'\u25A0'), colored(255,120,0,'\u25A0'), colored(128,0,128,'\u25A0'))
        print(dice)
        n = input('Which die do you choose? ["1" for white, "2" for yellow, etc., "reroll"]: ')
        if n != 'reroll':
            n2 = int(n) - 1
        else:
            n2 = 7
        
        if n2 != 7:
            while n != 'reroll' and  n != '1' and  n != '2' and  n != '3' and  n != '4' and  n != '5' and  n != '6' or dice[int(n2)] == 0:
                n = input('ERROR Which die do you choose? [1,2,3,4,5,6,reroll]: ')
                if n != 'reroll':
                    n2 = int(n) - 1
                else:
                    n2 = n1
        
        while n == 'reroll':
            for j in range(0,6):
                if dice[j] != 0:
                    dice[j] = random.randint(1,6)
            print(' \u25A0 ', colored(255,255,0,'\u25A0'), colored(0,0,255,'\u25A0'), colored(0,255,0,'\u25A0'), colored(255,120,0,'\u25A0'), colored(128,0,128,'\u25A0'))
            print(dice)
            n=input('Which die do you choose? [1,2,3,4,5,6,reroll]: ')
            while n != 'reroll' and  n != '1' and  n != '2' and  n != '3' and  n != '4' and  n != '5' and  n != '6':
                n = input('ERROR Which die do you choose? [1,2,3,4,5,6,reroll]: ')
        
        n2 = int(n)-1
        chosen[n2] = dice[n2]
        
        for j in range(0,6):
            if dice[j] < dice[n2] and dice[j] != 0:
                spare[j] = dice[j]
                dice[j] = 0
        
        dice[n2] = 0
        
        if dice == [0,0,0,0,0,0]:
            print('')
            print('TURN END')
            print('Spare dice: ')
            print(' \u25A0 ', colored(255,255,0,'\u25A0'), colored(0,0,255,'\u25A0'), colored(0,255,0,'\u25A0'), colored(255,120,0,'\u25A0'), colored(128,0,128,'\u25A0'))
            print(spare)
            print('')
            print('Chosen dice: ')
            print(' \u25A0 ', colored(255,255,0,'\u25A0'), colored(0,0,255,'\u25A0'), colored(0,255,0,'\u25A0'), colored(255,120,0,'\u25A0'), colored(128,0,128,'\u25A0'))
            print(chosen)
            x = input('Press "enter" for next turn. Type "end" to finish: ')
            if x == '':
                a = a+1
            elif x == 'end':
                sys.exit()
        
        if a == 0:
            for j in range(0,6):
                if dice[j] != 0:
                    dice[j] = random.randint(1,6)
            
            print('\u25A0 ', colored(255,255,0,'\u25A0'), colored(0,0,255,'\u25A0'), colored(0,255,0,'\u25A0'), colored(255,120,0,'\u25A0'), colored(128,0,128,'\u25A0'))
            print(dice)
            n = input('Which die do you choose? ["1" for white, "2" for yellow, etc., "reroll"]: ')
            if n != 'reroll':
                n3 = int(n) - 1
            else:
                n3 = 7
            
            if n3 != 7:
                while n != 'reroll' and  n != '1' and  n != '2' and  n != '3' and  n != '4' and  n != '5' and  n != '6' or dice[int(n3)] == 0:
                    n = input('ERROR Which die do you choose? [1,2,3,4,5,6,reroll]: ')
                    if n != 'reroll':
                        n3 = int(n) - 1
                    else:
                        n3 = n1
            
            while n == 'reroll':
                for j in range(0,6):
                    if dice[j] != 0:
                        dice[j] = random.randint(1,6)
                print(' \u25A0 ', colored(255,255,0,'\u25A0'), colored(0,0,255,'\u25A0'), colored(0,255,0,'\u25A0'), colored(255,120,0,'\u25A0'), colored(128,0,128,'\u25A0'))
                print(dice)
                n=input('Which die do you choose? [1,2,3,4,5,6,reroll]: ')
                while n != 'reroll' and  n != '1' and  n != '2' and  n != '3' and  n != '4' and  n != '5' and  n != '6':
                    n = input('ERROR Which die do you choose? [1,2,3,4,5,6,reroll]: ')
            
            n3 = int(n)-1
            chosen[n3] = dice[n3]
            
            for j in range(0,6):
                if j != n3 and dice[j] != 0:
                    spare[j] = dice[j]
            
            print('')
            print('TURN END')
            print('Spare dice: ')
            print(' \u25A0 ', colored(255,255,0,'\u25A0'), colored(0,0,255,'\u25A0'), colored(0,255,0,'\u25A0'), colored(255,120,0,'\u25A0'), colored(128,0,128,'\u25A0'))
            print(spare)
            print('')
            print('Chosen dice: ')
            print(' \u25A0 ', colored(255,255,0,'\u25A0'), colored(0,0,255,'\u25A0'), colored(0,255,0,'\u25A0'), colored(255,120,0,'\u25A0'), colored(128,0,128,'\u25A0'))
            print(chosen)
            
            x = input('Press "enter" for next turn. Type "end" to finish: ')
            if x == '':
                time.sleep(0)
            elif x == 'end':
                sys.exit()