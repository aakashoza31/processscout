import sand3d as s3d

SIDE = 25.4
HEIGHT = 22.225
WALL = 3.175
CAVITY_DEPTH = 15.875
CORNER_RADIUS = 2.54

body = s3d.box("Body", SIDE, SIDE, HEIGHT)
s3d.fillet(body, CORNER_RADIUS, edges="side")
cavity = s3d.at(s3d.box("cavity", SIDE - 2 * WALL, SIDE - 2 * WALL, CAVITY_DEPTH), z=(HEIGHT - CAVITY_DEPTH) / 2)
s3d.cut(body, cavity)