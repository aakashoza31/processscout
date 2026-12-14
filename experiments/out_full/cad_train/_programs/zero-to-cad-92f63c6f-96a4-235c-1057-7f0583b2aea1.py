import sand3d as s3d

WIDTH = 80.0
DEPTH = 60.0
THICKNESS = 6.0
GROOVE_OFFSET = 5.0
GROOVE_DEPTH = 2.0
CHAMFER = 0.8
HOLE_MARGIN = 12.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 2.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 5.0
SLOT_DEPTH_FRAC = 0.5
HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 7.0
CBORE_DEPTH = 3.0

slot_depth = THICKNESS * SLOT_DEPTH_FRAC
plate = s3d.box("Plate", WIDTH, DEPTH, THICKNESS)
s3d.chamfer(plate, CHAMFER, edges="top")
# The side recess is centered on the right edge and half the plate height.
slot_tool = s3d.at(s3d.box("slot cutter", slot_depth + THICKNESS, SLOT_LENGTH, SLOT_WIDTH), x=WIDTH / 2 - slot_depth / 2, y=0, z=THICKNESS / 2 - SLOT_WIDTH / 2)
s3d.cut(plate, slot_tool)
s3d.hole(plate, HOLE_DIAMETER, cbore=(CBORE_DIAMETER, CBORE_DEPTH), on=s3d.grid(2, 2, WIDTH - 2 * HOLE_MARGIN, DEPTH - 2 * HOLE_MARGIN).move(y=0))