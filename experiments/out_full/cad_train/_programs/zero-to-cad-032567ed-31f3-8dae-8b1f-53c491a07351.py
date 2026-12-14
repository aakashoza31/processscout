import sand3d as s3d

LENGTH = 80.0
WIDTH = 20.0
THICKNESS = 5.0
SLOT_LENGTH = 10.0
SLOT_WIDTH = 4.0
SLOT_COUNT = 5
SLOT_SPACING = 12.0
CHAMFER = 1.0
TAP_HOLE_POSITION = 30.0
TAP_HOLE_OFFSET = 0.0
TAP_HOLE_DIAMETER = 3.3
RIB_HEIGHT = 2.0
RIB_MARGIN = 2.0
EDGE_FILLET = 0.5

plate = s3d.extrude("Plate", s3d.rect(LENGTH, WIDTH), THICKNESS)
s3d.chamfer(plate, CHAMFER, edges="side")
s3d.fillet(plate, EDGE_FILLET, edges="top")
s3d.hole(plate, TAP_HOLE_DIAMETER, on=(TAP_HOLE_POSITION - LENGTH / 2, TAP_HOLE_OFFSET))
slot_tool = s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS * 3)
slot_tools = s3d.at(slot_tool, on=s3d.grid(SLOT_COUNT, 1, SLOT_SPACING), z=-THICKNESS)
s3d.cut(plate, slot_tools)