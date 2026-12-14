import sand3d as s3d
import math

OUTER_RADIUS = 40.0
INNER_RADIUS = 8.0
PLATE_THICKNESS = 5.0
COUNTERSINK_ANGLE = 90.0
COUNTERSINK_DEPTH = 2.0
CLEARANCE_HOLE_DIAMETER = 4.0
CLEARANCE_HOLE_OFFSET = 25.0
FILLET_RADIUS = 0.3
RIB_WIDTH = 4.0
RIB_LENGTH = 15.0
RIB_HEIGHT = 1.5

plate = s3d.cylinder("Washer", 2 * OUTER_RADIUS, PLATE_THICKNESS)
s3d.hole(plate, 2 * INNER_RADIUS)
s3d.hole(plate, 2 * INNER_RADIUS, csk=(2 * (INNER_RADIUS + COUNTERSINK_DEPTH * math.tan(math.radians(COUNTERSINK_ANGLE / 2))), COUNTERSINK_ANGLE))
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER, on=s3d.grid(2, 2, CLEARANCE_HOLE_OFFSET * math.sqrt(2), CLEARANCE_HOLE_OFFSET * math.sqrt(2)))

def rib(x, y):
    shape = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_LENGTH, r=FILLET_RADIUS), RIB_HEIGHT)
    return s3d.at(shape, x=x, y=y, z=PLATE_THICKNESS)

ribs = [rib(0, OUTER_RADIUS / 2), rib(OUTER_RADIUS / 2, 0), rib(0, -OUTER_RADIUS / 2), rib(-OUTER_RADIUS / 2, 0)]
s3d.join(plate, ribs)