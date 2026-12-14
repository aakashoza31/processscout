import sand3d as s3d

LEFT_X = -46.77
RIGHT_X = 58.57
TOP_Y = 27.2
BOTTOM_Y = -24.9
DEPTH = 25.4

LENGTH = RIGHT_X - LEFT_X
WIDTH = TOP_Y - BOTTOM_Y

solid = s3d.box("Solid", LENGTH, WIDTH, DEPTH)
s3d.at(solid, x=(LEFT_X + RIGHT_X) / 2, y=(BOTTOM_Y + TOP_Y) / 2)