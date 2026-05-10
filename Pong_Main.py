import pygame as pg
import random as rand
import time
import csv
import pandas as pd
import openpyxl
import sys  
pg.init()

pg.font.init()
font = pg.font.SysFont("Bauhaus 93", 30)
pg.mouse.set_visible(False)
#making a clock:
#Clock = pg.time.Clock() #not neccessary atm (at the moment to all my fellow non-hipsters out there)
## in future, always use functions so that your assets will become modules

#faster the longer it goes (slight increase each time) DONE
#make a game menu DONE (BUT IT'S NOT THAT GOOD) -- improve

#make sure the game can be closed properly

#MAKE IT CHANGE COLOR THE FASTER IT GOES, OR ADD PARTICLES OR SOMETHING (ADD  PARTICLES TO HITTING THE BALL NO MATTER THE SPEED IT'D BE PRETTY COOL")__DO THIS
#make an arrow to tell players which way the ball is going to head in at the start (THIS ONES HARD - NEEDS RESEARCH) DONE,  ARROW IS TOO EASY ANYWAY, I JUST MADE A WARNING LMAO


##increase bar speed as level increases, or increase after certain level + give message that the bar speed has increased





#excel file load to keep highscores the same. DONE

highscore_save = pd.read_excel(r'C:\Users\Admin\Desktop\Pong\Highscore_Save.xlsx')

highscore_list = highscore_save.values.tolist()

#excel file load so I can change file using python
filename = r'C:\Users\Admin\Desktop\Pong\Highscore_Save.xlsx'
wb = openpyxl.load_workbook(filename)
ws = wb.worksheets[0]






#powers : slow time, increase speed of bar, increase shot power, make bar durability so that the bar might break if hit 5 times with a strong shot attack, but then make the ball go slow
#(all whilst adding asthetic changes to compensate and all that good stuff
screen = pg.display.set_mode(size = (800, 600))
pg.display.set_caption("PONG")


gameloop = True


##Count numbers
count3 = pg.image.load(r'C:\Users\Admin\Desktop\Pong\Assets for Pong\3_count.png')
count2 = pg.image.load(r'C:\Users\Admin\Desktop\Pong\Assets for Pong\2_count.png')
count1 = pg.image.load(r'C:\Users\Admin\Desktop\Pong\Assets for Pong\1_count.png')

#GOAL___________________________--
GOAL = pg.image.load(r'C:\Users\Admin\Desktop\Pong\Assets for Pong\GOAL.png')
#icon____________-
Icon = pg.image.load(r'C:\Users\Admin\Desktop\Pong\Assets for Pong\Icon.png')
Icon = pg.transform.scale(Icon, (101, 10))
#Title for the start of the game and the start image to tell you to press space also high score
Title = pg.image.load(r'C:\Users\Admin\Desktop\Pong\Assets for Pong\Title.png')
pg.display.set_icon(Icon)
Start = pg.image.load(r'C:\Users\Admin\Desktop\Pong\Assets for Pong\Start.png')

Highscore = pg.image.load(r'C:\Users\Admin\Desktop\Pong\Assets for Pong\Highscore.png')

#ball____
ball = pg.image.load(r'C:\Users\Admin\Desktop\Pong\Assets for Pong\PongBall.png')
Ball = pg.transform.scale(ball, (30, 30))



#____Warning sign__________:
warn = pg.image.load(r'C:\Users\Admin\Desktop\Pong\Assets for Pong\Warning.png')
warn = pg.transform.scale(warn, (30, 120))


#pong bars________
Bar1 = pg.image.load(r'C:\Users\Admin\Desktop\Pong\Assets for Pong\PongBar.png')
Bar2 = pg.image.load(r'C:\Users\Admin\Desktop\Pong\Assets for Pong\PongBar.png')
Bar1 = pg.transform.scale(Bar1, (30, 150))
Bar2 = pg.transform.scale(Bar2, (30, 150))
Bar1X = 790
Bar1Y = 225
Bar2X = -20

Bar2Y = 225

X = 370
Y = 270
#ball speed
random = [-10, 10]
Xrandom = random[rand.randint(0, 1)]/10
Xran_sub1 = Xrandom
Xran_sub2 = Xrandom
Yrandom = random[rand.randint(0, 1)]/10

#distancebetweenbar and ball


def distance(X, Y, Bar1X, Bar2X, Bar1Y, Bar2Y):
    #3 for bar1 and 3 for bar2
    global Bar1dis
    Bar1dis = ((X-Bar1X)**2 + (Y - (Bar1Y))**2)**0.5
    
    global Bar1dis2
    Bar1dis2 = ((X-Bar1X)**2 + (Y - (Bar1Y+50))**2)**0.5
    
    global Bar1dis3
    Bar1dis3 = ((X-Bar1X)**2 + (Y - (Bar1Y+100))**2)**0.5


    
    global Bar2dis
    Bar2dis = ((X-(Bar2X))**2 + (Y - Bar2Y)**2)**0.5

    global Bar2dis2
    Bar2dis2 = ((X-(Bar2X))**2 + (Y - (Bar2Y+50))**2)**0.5
    
    global Bar2dis3
    Bar2dis3 = ((X-(Bar2X))**2 + (Y - (Bar2Y+100))**2)**0.5
    
    return(Bar1dis)
    return(Bar1dis2)
    return(Bar1dis3)
    
    return(Bar2dis)
    return(Bar2dis2)
    return(Bar2dis3)
#counter for certain events related to start or end in game (also difficulty)___________
count = 0
#timer for the stay of the red bar_________

#to restart and stuff___________
roundcount = False #multiplayer is True, make another var for verses


Bar1Y_change = 0

Bar2Y_change = 0


score1 =0
score2 = highscore_list[0][0]

level_number = 1

score_save = 0






##############################################################################

#________________________GAME LOOP___GAME LOOP_______________________________#

##############################################################################
exit_ = False
#game loop
while gameloop == True:
    if exit_ == True:
        game_loop = False
    
                
        
    screen.fill("black")
    
        
        
        
    

    
    
    score = font.render(str(score2), False, (255, 255, 255))
    
    #3, 2,, 1, go
    #Main menu:
    if count == 0:
        warn_ready = False
        score_save = -10
        level_number = 1
        score1 = 0
        score = font.render(str(score2), False, (255, 255, 255))
        true_score_display = "SCORE: " + str(score1)
        true_score = font.render(true_score_display, False, (255, 255, 255))
        
        screen.blit(Title, (130, 100))
        screen.blit(Start, (320, 300))
        screen.blit(Highscore, (10, 10))
        screen.blit(score, (180, 12))
        
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_SPACE:
                    roundcount = True
                
        
    if roundcount  == True and count == 0 : #start game
        screen.fill("black")
        screen.blit(count3, (350, 200))
        pg.display.update()
        time.sleep(1)
        screen.fill("black")
        screen.blit(count2, (350, 200))
        pg.display.update()
        time.sleep(1)
        screen.fill("black")
        screen.blit(count1, (350, 200))
        pg.display.update()
        time.sleep(1)
        screen.fill("black")

        




        

        

        Bar1X = 790
        Bar1Y = 225
        Bar2X = -20
        Bar2Y = 225
        
        Bar1Y_change = 0
        Bar2Y_change = 0
        
        X = 370
        Y = 270
        random = [-7, 7]
        Xrandom = random[rand.randint(0, 1)]/10
        Xran_sub1 = Xrandom
        Xran_sub2 = Xrandom
        Yrandom = random[rand.randint(0, 1)]/10

    if roundcount == True:
         # in game score count
        screen.blit(Highscore, (10, 10))
        screen.blit(score, (180, 12))
        
        screen.blit(true_score, (10, 40))
        #bar1   
        screen.blit(Bar1, (Bar1X, Bar1Y))
        #bar2
        screen.blit(Bar2, (Bar2X, Bar2Y))
        #the ball
        screen.blit(Ball, (X, Y))

        warn_ready = True

        #_____Warning for which direction___________
        
         
        
        #checking distances:
        distance(X, Y, Bar1X, Bar2X, Bar1Y, Bar2Y)

        

        score_9 = 0

        if score1 % 10 == 0 and score1 != 0 and score1 != score_save:
                
                score_9 = score1 
                score_save = score1
                level_number += 1
                Xrandom_save = Xrandom

                

                if Xrandom >0:
                   
                    Xrandom +=0.3
                if Yrandom >0:
                   
                    Yrandom +=0.3
                if Xrandom <0:
                  
                    Xrandom -=0.3
                if Yrandom < 0:
                  
                    Yrandom -=0.3

                if Xran_sub1 == Xrandom_save:
                    
                    Xran_sub2 = 0
                    Xran_sub1 = Xrandom
                    
                    
                    

                elif Xran_sub2 == Xrandom_save:
                    
                    Xran_sub1 = 0
                    Xran_sub2 = Xrandom
                    
                    
                    

                


                

                distance(X, Y, Bar1X, Bar2X, Bar1Y, Bar2Y)


        if score1 >= score_save and score1 <= (score_save+2):
    
            level_text = font.render(("Level: " + str(level_number)) , True, ("white"))
            screen.blit(level_text, (10, 70))
                    
      

                
                

                


        
       
        
        #__________Vector Rebound____________#
        
        #boundaries ball

        
        
        if (Bar1dis <= 60 or Bar1dis2 <=60 or Bar1dis3 <= 60):
            
            if Xran_sub1 == Xrandom:
                
                
                Xrandom = Xrandom *-1



                Xran_sub1 = 0
                Xran_sub2 = Xrandom
                score1+=1
                
                if score1>score2:
                     score2 = score1
                     ws["A2"] = score2
        
                     wb.save(filename)
                     
                
                
                      
                


        if (Bar2dis <= 50 or Bar2dis2 <=50 or Bar2dis3 <= 50) :
           
            if Xran_sub2 == Xrandom:
               
                
                Xrandom = Xrandom*-1


                Xran_sub2 = 0
                Xran_sub1 = Xrandom
                score1+=1

                if score1>score2:
                     score2 = score1
                     ws["A2"] = score2
        
                     wb.save(filename)
        
                
                
        if Y>= 570 or Y <= 0:
            Yrandom = Yrandom*-1
        

        if Xrandom == 0:
            Xrandom = Xran_sub
        

        X += Xrandom
        Y += Yrandom






        
    # BARS___________________________________
    
        for event in pg.event.get():
            
            if event.type == pg.KEYDOWN: # if a key is pressed and it is this key, do this
                ##bar1 (to the right)
                if event.key == pg.K_DOWN :
                    Bar1Y_change = 1
                    
                if event.key == pg.K_UP :
                    Bar1Y_change = -1


                ##bar2 (to the left)
                if event.key == pg.K_s:
                    Bar2Y_change = 1
                    
                if event.key == pg.K_w :
                    Bar2Y_change = -1

            if event.type == pg.KEYUP:
                #bar1
                if event.key == pg.K_DOWN or event.key == pg.K_UP:
                    Bar1Y_change = 0
                #bar2
                if event.key == pg.K_w or event.key == pg.K_s:
                    Bar2Y_change = 0

            for event in pg.event.get():
                if event.type == pg.QUIT:
                    exit = True
                        





            


                
        ##changing X and Y of the bars
         
        Bar1Y += Bar1Y_change

         
        Bar2Y += Bar2Y_change

        #adding boundaries
        #bar 1 boundaries
        if Bar1Y >= 450:
            Bar1Y = 449
        elif Bar1Y <= 0:
            Bar1Y =1

        #bar 2 boundaries
        if Bar2Y >= 450:
            Bar2Y = 449
        elif Bar2Y <= 0:
            Bar2Y =1


    
            
        
        
        
        
    
    
           
    #display
    
    pg.display.update()
    #_________________________--Warn here--_____________
    if count == 0:
        
        if Xrandom == -0.7 and warn_ready == True:
            
            screen.blit(warn, (250 , 200))
            pg.display.update()
        elif Xrandom == 0.7 and warn_ready == True:
            screen.blit(warn, (490, 200))
            pg.display.update()
        time.sleep(1)

    ##rechecking wether or not keys are pressed so I don't get the sliding bug again

    

    if roundcount == True:
        count+=1

    #Winning (ball hits sides)



    #level change:
    
        
        
        
        
        
        
        
    

    
        

    

    if X >= 770 or X <= 0:
        screen.blit(GOAL, (180, 200))
        pg.display.update()
        roundcount = False
        count = 0 #main menu #change only when they get past the "do you wish to continue part"
        time.sleep(2)
        X = 370
        Y = 270

    true_score_display = "SCORE: " + str(score1)
    true_score = font.render(true_score_display, False, (255, 255, 255))

    #_ Setting for highscore_



pg.quit()      
exit()
    







