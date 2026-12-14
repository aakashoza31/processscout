import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
HEIGHT = 20.0
TOP_DIAMETER = 70.0
COUNTERBORE_DIAMETER = 60.0
COUNTERBORE_DEPTH = 5.0
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_RADIUS = 35.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
SLOT_DEPTH = 5.0

body = s3d.extrude("ring", s3d.circle(OUTER_DIAMETER), HEIGHT, taper=math.degrees(math.atan((OUTER_DIAMETER - TOP_DIAMETER) / (2 * HEIGHT))))
s3d.hole(body, INNER_DIAMETER)
s3d.pocket(body, s3d.circle(COUNTERBORE_DIAMETER), depth=COUNTERBORE_DEPTH)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))
slot = s3d.at(s3d.box("side_slot", SLOT_DEPTH + HEIGHT, SLOT_WIDTH, SLOT_LENGTH), x=OUTER_DIAMETER / 2 - SLOT_DEPTH / 2, z=HEIGHT / 2 - SLOT_LENGTH / 2)
slots = s3d.transform(s3d.copy(slot), mirror="x")
body = s3d.cut(body, slot, slots)
s3d.soften(body, FILLET_RADIUS, angle=30)