import turtle
def gcd(a,b):
    tmp=a%b
    if tmp <=0.00000001:
        return a
    return a*gcd(b,tmp)/tmp

def draw_polygon(n, side_length):
    a=360/n
    b=gcd(360,a)
    c=int(b/a)
    print(c)
    for _ in range(c):
        turtle.forward(side_length)
        turtle.left(360 / n)

# 少数の辺を持つ正多角形を描く
num_sides = float(input("正多角形の辺の数 (N): "))
side_length = 400

draw_polygon(num_sides, side_length)

# メッセージを表示してEnterを押すと終了する
input("Enterを押すと終了します...")
turtle.bye()
