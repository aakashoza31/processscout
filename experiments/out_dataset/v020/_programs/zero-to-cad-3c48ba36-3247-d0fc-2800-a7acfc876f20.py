import sand3d as s3d

WIDTH = 70
DEPTH = 50
HEIGHT = 30
HOLE_DIAMETER = 8
EDGE_RADIUS = 1

body = s3d.box("body", WIDTH, DEPTH, HEIGHT)
s3d.hole(body, HOLE_DIAMETER)
s3d.soften(body, EDGE_RADIUS)