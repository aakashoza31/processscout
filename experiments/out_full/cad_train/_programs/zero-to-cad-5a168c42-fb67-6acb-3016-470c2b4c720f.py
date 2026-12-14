import sand3d as s3d

WIDTH = 80.0
DEPTH = 80.0
THICKNESS = 10.0
HOLE_DIAMETER = 12.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 8.0
SLOT_OFFSET = 35.0
FILLET_RADIUS = 0.8

plate = s3d.extrude("plate", s3d.rect(WIDTH, DEPTH), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER)
slot_tool = s3d.extrude("horizontal slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS)
s3d.cut(plate, s3d.at(slot_tool, x=-SLOT_OFFSET), s3d.at(s3d.copy(slot_tool), x=SLOT_OFFSET))
vertical_tool = s3d.extrude("vertical slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS)
s3d.cut(plate, s3d.at(vertical_tool, y=-SLOT_OFFSET), s3d.at(s3d.copy(vertical_tool), y=SLOT_OFFSET))
s3d.fillet(plate, FILLET_RADIUS, edges="side")