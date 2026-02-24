import turtle
import colorsys

# Turtleのセットアップ
t = turtle.Turtle()
t.speed(0)  # 描画速度を最速に設定

# 色相の初期値
hue = 0

# 線を描画しながら色を変化させる
for i in range(360):
    # HSVからRGBに変換
    r, g, b = colorsys.hsv_to_rgb(hue / 360, 1.0, 1.0)
    
    # 色を設定（RGBカラーコード）
    t.pencolor(r, g, b)
    
    # 線を描画
    t.forward(100)
    t.left(123)
    
    # 色相を増やす
    hue += 1  # 色相を速く変化させることで虹のような色の変化を実現

# 終了処理
turtle.done()
