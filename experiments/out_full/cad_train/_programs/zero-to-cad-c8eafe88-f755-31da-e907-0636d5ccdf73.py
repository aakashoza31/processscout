import sand3d as s3d
import math

OUTER_DIA = 80.0
PLATE_THK = 5.0
RECESS_DIA = 40.0
RECESS_DEPTH = 2.0
INNER_FILLET = 0.5
CSK_ANGLE = 82.0
HOLE_DIA = 6.0
HOLE_PAT_RADIUS = 30.0
CSK_DEPTH = PLATE_THK
RIB_WIDTH = 12.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 2.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = 10.0

plate = s3d.cylinder("Plate", OUTER_DIA, PLATE_THK)
s3d.pocket(plate, s3d.circle(RECESS_DIA), depth=RECESS_DEPTH, on=plate.face("bottom"))
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), on=s3d.ring(4, OUTER_DIA / 2 - RIB_LENGTH / 2), z=PLATE_THK)
s3d.join(plate, ribs)
holes = s3d.ring(6, HOLE_PAT_RADIUS).move(z=PLATE_THK + RIB_HEIGHT)
s3d.hole(plate, HOLE_DIA, on=holes, csk=(HOLE_DIA + 2 * CSK_DEPTH * math.tan(math.radians(CSK_ANGLE) / 2), CSK_ANGLE))
s3d.hole(plate, HOLE_DIA, on=(0, 0, PLATE_THK + RIB_HEIGHT), csk=(HOLE_DIA + 2 * CSK_DEPTH * math.tan(math.radians(CSK_ANGLE) / 2), CSK_ANGLE))
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_DEPTH, PLATE_THK + 0.1), x=OUTER_DIA / 2 - SLOT_WIDTH / 2, z=0)
s3d.cut(plate, slot)