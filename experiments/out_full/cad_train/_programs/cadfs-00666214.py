import sand3d as s3d

HALF_WIDTH = 6.02
HALF_HEIGHT = 6.79
EXTRUSION_DEPTH = 25.4
HOLE_RADIUS = 5.72

block = s3d.box("Block", 2 * HALF_WIDTH, 2 * HALF_HEIGHT, 2 * EXTRUSION_DEPTH)
s3d.hole(block, 2 * HOLE_RADIUS, on=s3d.Frame((0, 0, EXTRUSION_DEPTH), normal=(1, 0, 0)))