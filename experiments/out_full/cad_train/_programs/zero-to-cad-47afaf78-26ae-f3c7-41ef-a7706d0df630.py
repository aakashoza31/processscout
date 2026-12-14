import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 12.0
HOLE_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 9.0
COUNTERSINK_ANGLE = 90.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 0.8
RIB_WIDTH = 6.0
RIB_LENGTH = 12.0
RIB_HEIGHT = 3.0
RIB_OFFSET = 8.0
HOLE_OFFSET = SLOT_LENGTH / 2 + 10.0

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="top")
slot = s3d.extrude("Slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + RIB_HEIGHT + 2.0, both=True)
s3d.cut(plate, slot)
s3d.hole(plate, HOLE_DIAMETER, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE), on=[s3d.Frame((HOLE_OFFSET, 0, PLATE_THICKNESS)), s3d.Frame((-HOLE_OFFSET, 0, PLATE_THICKNESS)), s3d.Frame((0, HOLE_OFFSET, PLATE_THICKNESS)), s3d.Frame((0, -HOLE_OFFSET, PLATE_THICKNESS))])
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="bottom")
rib_x = PLATE_LENGTH / 2 - RIB_OFFSET - RIB_WIDTH / 2
rib_y = PLATE_WIDTH / 2 - RIB_OFFSET - RIB_LENGTH / 2
rib = s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT)
ribs = s3d.at(rib, on=[s3d.Frame((rib_x, rib_y, 0)), s3d.Frame((-rib_x, rib_y, 0)), s3d.Frame((rib_x, -rib_y, 0)), s3d.Frame((-rib_x, -rib_y, 0))])
s3d.join(plate, ribs)