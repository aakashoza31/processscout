import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 6.0
TAB_LENGTH = 20.0
TAB_WIDTH = 10.0
BRIDGE_WIDTH = 4.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 2.0
SLOT_OFFSET_Y = 0.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 25.0
CHAMFER_DISTANCE = 0.8

plate = s3d.extrude("parametric_part", s3d.poly([(-50,-26),(30,-26),(30,2),(50,2),(50,26),(30,26),(30,14),(-50,14)], chamfer=CHAMFER_DISTANCE), BASE_THICKNESS)
slot_tool = s3d.extrude("slot_tool", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), BASE_THICKNESS + CHAMFER_DISTANCE * 2)
s3d.at(slot_tool, z=-CHAMFER_DISTANCE)
s3d.cut(plate, slot_tool)
s3d.hole(plate, HOLE_DIAMETER, on=(40,1))