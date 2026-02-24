import turtle as Tu
import colorsys
import math
import random
num=[]
len=[]
alpha=[]
beta=[]
gamma=[]
t=Tu.Turtle()
s=Tu.Screen()
s.bgcolor('black')
def gcd(a,b):
    tmp=a%b
    if tmp <=0.00000001:
        return a
    return a*gcd(b,tmp)/tmp

def draw_polygon(number,num,len):
    hue=0
    t.speed(0)
    for i in range(number):
        alpha.append(360/num[i])
        beta.append(gcd(360,alpha[i]))
        gamma.append(int(beta[i]/alpha[i]))
        print(alpha[i],beta[i],gamma[i])
    for j in range(math.prod(gamma)):
        for i in range(number):
            # HSVからRGBに変換
            r, g, b = colorsys.hsv_to_rgb(hue / 360, 1.0, 1.0)
            # 色を設定（RGBカラーコード）
            t.pencolor(r, g, b)
            t.forward(len[i]-j*0.5)
            t.left(360/num[i])
            hue+=1.0
        if j==2000 or len[i]-j*0.1<=0:
            break
# 少数の辺を持つ正多角形を描く
print("階級")
number=random.randint(1,10)
for i in range(number):
    print(i+1,"つめ")
    num.append(round(random.uniform(2,8),1))
    print("長さ")
    len.append(random.uniform(50,300))
    print(num,len)

draw_polygon(number,num,len)

# メッセージを表示してEnterを押すと終了する
input("Enterを押すと終了します...")
turtle.bye()
