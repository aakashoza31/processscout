import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 30.0
PLATE_THICKNESS = 5.0
GUSSET_HEIGHT = 12.0
EDGE_CHAMFER = 1.0
HOLE_DIA = 6.0
HOLE_SPACING = 40.0
NOTCH_WIDTH = 12.0
NOTCH_DEPTH = 4.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 4.0

plate = s3d.extrude("Plate", s3d.poly([(-PLATE_LENGTH / 2, -PLATE_WIDTH / 2), (-PLATE_LENGTH / 2, PLATE_WIDTH / 2), (0, PLATE_WIDTH / 2 + GUSSET_HEIGHT), (PLATE_LENGTH / 2, PLATE_WIDTH / 2), (PLATE_LENGTH / 2, -PLATE_WIDTH / 2)]), PLATE_THICKNESS)
plate = s3d.at(plate, z=RIB_HEIGHT)
notch_tool = s3d.box("Notch cutters", NOTCH_WIDTH, NOTCH_DEPTH, PLATE_THICKNESS + 2 * PLATE_THICKNESS)
notches = s3d.at(notch_tool, on=s3d.grid(1, 2, 0, PLATE_WIDTH - NOTCH_DEPTH), z=RIB_HEIGHT - PLATE_THICKNESS)
s3d.cut(plate, notches)
s3d.hole(plate, HOLE_DIA, on=s3d.grid(2, 1, HOLE_SPACING, on=plate.face("top")), depth=PLATE_THICKNESS)
rib = s3d.box("Bottom rib", PLATE_LENGTH - 20, RIB_THICKNESS, RIB_HEIGHT)
s3d.join(plate, rib)
s3d.chamfer(plate, EDGE_CHAMFER, edges="top")