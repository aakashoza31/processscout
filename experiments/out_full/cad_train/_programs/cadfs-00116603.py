import sand3d as s3d

WIDTH = 52.73
HEIGHT = 37.73
DEPTH = 25
FILLET_RADIUS = 5
FILLET_SEGMENTS = 8

part = s3d.box("Part", WIDTH, DEPTH, HEIGHT)
s3d.fillet(part, FILLET_RADIUS, edges="top")