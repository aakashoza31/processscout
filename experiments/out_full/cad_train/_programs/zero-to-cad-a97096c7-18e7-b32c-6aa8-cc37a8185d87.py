import sand3d as s3d

BODY_WIDTH = 80
BODY_HEIGHT = 60
BODY_DEPTH = 20
WALL_THICKNESS = 2
POCKET_WIDTH = 40
POCKET_HEIGHT = 30
POCKET_DEPTH = 5
FLANGE_WIDTH = 70
FLANGE_HEIGHT = 20
FLANGE_THICKNESS = 4
CHAMFER = 0.8
MOUNT_HOLE_DIA = 4
HOLE_SPACING = 30

body = s3d.box("Housing", BODY_WIDTH, BODY_HEIGHT, BODY_DEPTH)
flange = s3d.at(s3d.box("Flange", FLANGE_WIDTH, FLANGE_HEIGHT, FLANGE_THICKNESS), z=-FLANGE_THICKNESS)
s3d.join(body, flange)
cavity_width = BODY_WIDTH - 2 * WALL_THICKNESS
cavity_height = BODY_HEIGHT - 2 * WALL_THICKNESS
cavity_depth = BODY_DEPTH - WALL_THICKNESS
cutter_extra = WALL_THICKNESS
cavity = s3d.at(s3d.box("Cavity cutter", cavity_width, cavity_height, cavity_depth + cutter_extra), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.chamfer(body, CHAMFER)
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, HOLE_SPACING))