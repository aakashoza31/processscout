import sand3d as s3d

WIDTH = 101.6
HEIGHT = 76.2
DEPTH = 25.4
CORNER_RADIUS = 5.08

part = s3d.box("Part", WIDTH, HEIGHT, DEPTH)
s3d.fillet(part, CORNER_RADIUS, edges="side")