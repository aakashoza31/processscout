import sand3d as s3d

WIDTH = 437.94
HEIGHT = 80.11
HOLE_D = 20.68
EXTRUSION_DEPTH = 33.528
HOLE_X = -154.33
HOLE_Y = 2.38

body = s3d.box("Body", WIDTH, HEIGHT, EXTRUSION_DEPTH)
s3d.hole(body, HOLE_D, on=(HOLE_X, HOLE_Y))