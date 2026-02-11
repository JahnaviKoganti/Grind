import math
from turtle import *

def hearta(k):
    return 15 * math.sin(k) ** 3

def heartb(k):
    return (12 * math.cos(k) - 5 * \
            math.cos(2 * k) - 2 * \
            math.cos(3 * k) - \
            math.cos(4 * k))

speed(0)
bgcolor("black")
for i in range(6000):
    goto(hearta(i) * 20, heartb(i) * 20)
    for j in range(1):
        color("red")
    dot()
goto(0, 0)
done()
'''
Happy new year Jahnvi. I am sorry if I am spelling your name wrong.😭😭😭. When this year started I still remeber I didnt know anything abt you. I didnt move on from my ex everything was really messed up, we were going thru our exams when I first saw you. Not much to say, u kind of know how i was. Wasnt intrested in any one else. Until one day u said that you were into me. Idk how but things changed for me that day. I wasnt expecting a girl like you to like me. And you know what all we went thru after that. Feb 14th we broke up and stopped talking. Then after few days you called me for that random guy who was in your class and who liked you and shi. Well idk but i kind of realized that you trusted me still. And then later we got together, and this time it was permanent. We went to mcd spent time together and everything. It really made me move on. I started to develop hard feelings for you. And then while everything was going right. I fucked it all up again by saying I didnt move on. But guess what that day night itself I thought abt it and I realized i geniunly liked you. And I really thought you were never gonna come back. But u still came back, and this time I made up my mind to never leave you. No matter what happens i will always love you my girl. I overthink alot. Idk if I will be able to help u always, idk if I will be able to be there for you all the time, idk if I can keep you happy, but one thing that I know is, I will never make you cry or a single drop of tears will ever come out of your eyes bcoz of me and I promise you that. I am sure that you expected smtg better to be written here, but to be honest whatever I wrote here rn I wrote it from my own heart. The journey of us meeting to end of year has been a roller coaster ride but thats what life is. Idk how things would be if everything was perfect between us. But the more things go wrong between us, the more I fall for you. I wish I met you before. I wish things were more simple between us. Not that I am complaining, everything is perfect between us currently. But I didnt wanted you to be stuck in all this mess. Loving is beautiful but not easy. And even then you chose me, I will never let you down my girl. This year I hope that you get whatever you want. I hope I dont be the reason you cry. I hope to give you everything you need. I am not perfect but I will always try be the perfect guy for you, i hope i be the one writing a paragraph for you even next new year. I love you my sweet heart.
'''