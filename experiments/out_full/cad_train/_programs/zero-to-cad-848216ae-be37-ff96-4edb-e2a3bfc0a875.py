import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 4.0
HOLE_DIAMETER = 8.5
HOLE_SPACING = 20.0
HOLE_OFFSET_Y = 10.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 30.0
SLOT_OFFSET_X = -20.0
GUSSET_WIDTH = 10.0
GUSSET_HEIGHT = 20.0
GUSSET_OFFSET_X = 25.0
CHAMFER_DISTANCE = 1.5

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING).move(y=HOLE_OFFSET_Y))
slot_tool = s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), PLATE_THICKNESS * 2)
s3d.cut(plate, s3d.at(slot_tool, x=SLOT_OFFSET_X, y=0, z=-PLATE_THICKNESS / 2))
gusset_tool = s3d.extrude("Gusset cutter", s3d.rect(GUSSET_WIDTH, GUSSET_HEIGHT), PLATE_THICKNESS * 2)
s3d.cut(plate, s3d.at(gusset_tool, x=GUSSET_OFFSET_X, y=0, z=-PLATE_THICKNESS / 2))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side")