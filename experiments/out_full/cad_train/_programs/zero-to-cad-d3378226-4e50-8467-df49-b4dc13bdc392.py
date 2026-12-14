import sand3d as s3d

ROD_LENGTH = 80.0
ROD_WIDTH = 20.0
ROD_HEIGHT = 12.0
SLOT_WIDTH = 8.0
SLOT_DEPTH = 6.0
SCREW_POSITION_ALONG = 30.0
SCREW_OFFSET_FROM_FACE = 6.0
SCREW_DIAMETER = 3.0
SCREW_HEAD_DIAMETER = 6.0
SCREW_HEAD_DEPTH = 2.0
CHAMFER_SIZE = 0.8
FILLET_RADIUS = 1.0

rod = s3d.box("Rod", ROD_WIDTH, ROD_HEIGHT, ROD_LENGTH)
s3d.chamfer(rod, CHAMFER_SIZE)
main_slot = s3d.at(s3d.box("Main slot", SLOT_WIDTH, SLOT_DEPTH + 2 * CHAMFER_SIZE, SLOT_DEPTH), y=ROD_HEIGHT / 2 - SLOT_DEPTH / 2, z=(ROD_LENGTH - SLOT_DEPTH) / 2)
s3d.cut(rod, main_slot)

step_width = SLOT_WIDTH * 0.5
step_length = SLOT_DEPTH * 0.5
step_depth = SLOT_DEPTH * 0.5
step = s3d.at(s3d.box("Slot step", step_width, step_depth + 2 * CHAMFER_SIZE, step_length), y=ROD_HEIGHT / 2 - step_depth / 2, z=ROD_LENGTH / 2 + SLOT_DEPTH / 2 - step_length / 2)
s3d.cut(rod, step)

screw_y = -ROD_WIDTH / 2 + SCREW_OFFSET_FROM_FACE
screw_z = SCREW_POSITION_ALONG
s3d.hole(rod, SCREW_DIAMETER, on=s3d.Frame((0, screw_y, screw_z), normal=(1, 0, 0)), depth=ROD_WIDTH + 2 * CHAMFER_SIZE, cbore=(SCREW_HEAD_DIAMETER, SCREW_HEAD_DEPTH + CHAMFER_SIZE))