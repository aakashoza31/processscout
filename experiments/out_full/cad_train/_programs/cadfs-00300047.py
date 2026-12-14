import sand3d as s3d

WIDTH = 50.8
DEPTH = WIDTH
HEIGHT = 25.4
FILLET_RADIUS = 1.27
BEVEL_ANGLE = 30

body = s3d.box("ParametricSolid", WIDTH, DEPTH, HEIGHT)
s3d.fillet(body, FILLET_RADIUS, edges="all")
