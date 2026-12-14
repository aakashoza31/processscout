import sand3d as s3d

WIDTH = 406.4
HEIGHT = 279.4
EXTRUSION_DEPTH = 279.4
EXTRUSION_OFFSET = 25.4
FILLET_RADIUS = 25.4

part = s3d.box("FilletedExtrusion", WIDTH, HEIGHT, EXTRUSION_DEPTH)
s3d.fillet(part, FILLET_RADIUS, edges="top")