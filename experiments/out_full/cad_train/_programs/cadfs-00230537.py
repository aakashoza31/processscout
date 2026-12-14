import sand3d as s3d

SIDE = 139.7
DEPTH = 19.05
HOLE_RADIUS = 3.175
HOLE_Y = -63.04

plate = s3d.extrude("Plate", s3d.rect(SIDE, SIDE), DEPTH)
s3d.hole(plate, HOLE_RADIUS * 2, on=(0, HOLE_Y))