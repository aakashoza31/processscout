import sand3d as s3d

HALF_SIDE = 18
HOLE_RADIUS = 16
EXTRUDE_DEPTH = 10
OFFSET_DISTANCE = 25
SEGMENT_COUNT = 64

plate = s3d.extrude("SquarePlateWithCircularHole", s3d.rect(HALF_SIDE * 2, HALF_SIDE * 2), EXTRUDE_DEPTH)
s3d.hole(plate, HOLE_RADIUS * 2)
