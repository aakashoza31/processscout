import sand3d as s3d

WIDTH = 152.6
HEIGHT = 88.71
DEPTH = 8.94
FILLET_RADIUS = 2.54

plate = s3d.box("ParametricPlate", WIDTH, HEIGHT, DEPTH)
s3d.fillet(plate, FILLET_RADIUS, edges="top")