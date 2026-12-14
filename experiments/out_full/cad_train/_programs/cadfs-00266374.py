import sand3d as s3d

LENGTH = 76.2
WIDTH = LENGTH
HEIGHT = LENGTH
CUT_DEPTH = 25.4
CAVITY_X0 = -72.56
CAVITY_X1 = -3.63
CAVITY_Y0 = 4.2
CAVITY_Y1 = 73.14

block = s3d.box("HollowBlock", LENGTH, WIDTH, HEIGHT)
s3d.pocket(block, s3d.rect(CAVITY_X1 - CAVITY_X0, CAVITY_Y1 - CAVITY_Y0), depth=CUT_DEPTH, on=block.face("top").move(x=(CAVITY_X0 + CAVITY_X1) / 2 + LENGTH / 2, y=(CAVITY_Y0 + CAVITY_Y1) / 2 - WIDTH / 2))