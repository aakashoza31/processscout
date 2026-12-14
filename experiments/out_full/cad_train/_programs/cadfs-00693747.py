import sand3d as s3d

SIDE = 101.6
HOLE_RADIUS = 6.35
THICKNESS = 3.175
SEGMENTS = 96

plate = s3d.extrude("Plate", s3d.rect(SIDE, SIDE), THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2)