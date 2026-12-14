import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
WALL_THICKNESS = 5.0
TOTAL_HEIGHT = 20.0
BEARING_DIAMETER = 22.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = 3.0
FILLET_RADIUS = 1.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0
SLOT_THROUGH = WALL_THICKNESS + 1.0

body = s3d.cylinder("Body", OUTER_DIAMETER, TOTAL_HEIGHT)
s3d.hole(body, BEARING_DIAMETER)
slot_tool = s3d.box("Slot cutter", SLOT_THROUGH, SLOT_WIDTH, SLOT_LENGTH)
slot_tool = s3d.at(slot_tool, x=OUTER_DIAMETER / 2 - SLOT_THROUGH / 2, z=TOTAL_HEIGHT / 2)
slot_other = s3d.transform(s3d.copy(slot_tool), mirror="x")
s3d.cut(body, slot_tool, slot_other)