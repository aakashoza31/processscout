import sand3d as s3d

PLATE_WIDTH = 60.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 10.0
RECESS_RADIUS = 25.0
RECESS_DEPTH = 2.0
SLOT_WIDTH = 3.0
SLOT_LENGTH = 6.0
SLOT_OFFSET = 16.0

plate = s3d.extrude("RoundedPlate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.pocket(plate, s3d.circle(RECESS_RADIUS * 2.0), depth=RECESS_DEPTH, on=plate.face("top"))
slot_tool = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2.0), z=-1.0)
s3d.cut(plate, s3d.at(slot_tool, on=s3d.ring(4, SLOT_OFFSET)))