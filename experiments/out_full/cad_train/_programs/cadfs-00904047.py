import sand3d as s3d

WIDTH = 350 * 2
DEPTH = 450
HEIGHT = 200
FILLET_RADIUS = 10
FILLET_SEGMENTS = 3

part = s3d.box("Part", WIDTH, DEPTH, HEIGHT)
s3d.fillet(part, FILLET_RADIUS, edges="all")