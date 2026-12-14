import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 50.0
PLATE_THICKNESS = 10.0
BLIND_HOLE_DIAMETER = 20.0
BLIND_HOLE_DEPTH = 6.0
CHAMFER_SIZE = 1.0
FILLET_RADIUS = 1.5
KNURL_SLOT_WIDTH = 2.0
KNURL_SLOT_LENGTH = 10.0
KNURL_COUNT = 12
COUNTERBORE_DIAMETER = 12.0
COUNTERBORE_DEPTH = 3.0
RECESS_DIAMETER = 30.0
RECESS_DEPTH = 2.0

plate = s3d.cylinder("plate", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.soften(plate, FILLET_RADIUS)
s3d.pocket(plate, s3d.circle(BLIND_HOLE_DIAMETER), depth=BLIND_HOLE_DEPTH, on=plate.face("bottom"))
s3d.pocket(plate, s3d.circle(RECESS_DIAMETER), depth=RECESS_DEPTH, on=plate.face("bottom"))
s3d.pocket(plate, s3d.circle(COUNTERBORE_DIAMETER), depth=COUNTERBORE_DEPTH, on=plate.face("bottom").move(x=OUTER_DIAMETER / 2 - COUNTERBORE_DIAMETER / 2))
slot = s3d.extrude("knurl_slot", s3d.rect(KNURL_SLOT_WIDTH, KNURL_SLOT_LENGTH), PLATE_THICKNESS * 2)
slot = s3d.at(slot, z=-PLATE_THICKNESS / 2)
slots = s3d.at(slot, on=s3d.ring(KNURL_COUNT, OUTER_DIAMETER / 2 - KNURL_SLOT_WIDTH / 2))
s3d.cut(plate, slots)