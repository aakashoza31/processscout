import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
EDGE_FILLET = 2.0
EDGE_CHAMFER = 1.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 8.0
SLOT_OFFSET_Y = 0.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
HOLE_ROWS = 2
HOLE_COLS = 3
RIB_WIDTH = 10.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
RIB_OFFSET_X = 15.0
RIB_OFFSET_Y = 15.0

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(plate, EDGE_CHAMFER, edges="bottom")
s3d.fillet(plate, EDGE_FILLET, edges="top")
slot_tool = s3d.at(s3d.box("Slot cutter", SLOT_LENGTH, SLOT_WIDTH, PLATE_THICKNESS + 2 * PLATE_THICKNESS), y=SLOT_OFFSET_Y, z=-PLATE_THICKNESS)
s3d.cut(plate, slot_tool)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))
rib_tool = s3d.box("Underside pocket tool", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
s3d.cut(plate, s3d.at(rib_tool, on=s3d.grid(2, 2, 2 * RIB_OFFSET_X, 2 * RIB_OFFSET_Y)))