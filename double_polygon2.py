import turtle
def gcd(a,b):
    tmp=a%b
    if tmp <=0.00000001:
        return a
    return a*gcd(b,tmp)/tmp

def draw_polygon(n,m, side_length1,side_length2):
    a=360/n
    b=gcd(360,a)
    c=int(b/a)
    print(a,b,c)
    d=360/m
    e=gcd(360,d)
    f=int(e/d)
    print(d,e,f)
    for _ in range(c*f):
        turtle.forward(side_length1)
        turtle.left(360 / n)
        turtle.forward(side_length2)
        turtle.left(360 / m)

# 少数の辺を持つ正多角形を描く
num_first = float(input("1つめ: "))
first_length = float(input("長さ"))
num_second = float(input("2つめ: "))
second_length = float(input("長さ"))
side_length = 500

draw_polygon(num_first,num_second,first_length,second_length)

# メッセージを表示してEnterを押すと終了する
input("Enterを押すと終了します...")
turtle.bye()
