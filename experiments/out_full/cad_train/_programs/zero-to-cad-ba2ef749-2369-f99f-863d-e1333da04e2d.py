import sand3d as s3d
import math

DISC_RADIUS = 40.0
DISC_THICKNESS = 10.0
HOLE_CENTER_RADIUS = 25.0
OCTAGON_RADIUS = 3.0
NUM_HOLES = 12
CHAMFER_DISTANCE = 0.5

part = s3d.cylinder("Part", DISC_RADIUS * 2, DISC_THICKNESS)
holes = s3d.ring(NUM_HOLES, HOLE_CENTER_RADIUS).turn(rz=360 / (NUM_HOLES * 2))
s3d.hole(part, OCTAGON_RADIUS, on=holes)