import sand3d as s3d
CASE_LENGTH = 80.0
CASE_WIDTH = 50.0
CASE_HEIGHT = 20.0
WALL_THICKNESS = 2.0
FRONT_BEVEL = 3.0
POCKET_LENGTH = 60.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 10.0
MOUNT_HOLE_DIAMETER = 2.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 5.0

inner_length = CASE_LENGTH - 2 * WALL_THICKNESS
inner_width = CASE_WIDTH - 2 * WALL_THICKNESS
rib_recess_length = CASE_LENGTH - 4 * WALL_THICKNESS
rib_recess_width = CASE_WIDTH - 4 * WALL_THICKNESS
case = s3d.box("Case", CASE_LENGTH, CASE_WIDTH, CASE_HEIGHT)
cavity = s3d.at(s3d.box("Interior", inner_length, inner_width, CASE_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(case, cavity)
s3d.chamfer(case, FRONT_BEVEL, edges="side")
s3d.pocket(case, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=case.face("top"))
s3d.hole(case, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, inner_length, inner_width))
s3d.pocket(case, s3d.rect(rib_recess_length, RIB_THICKNESS), depth=RIB_HEIGHT, on=case.face("bottom"))
s3d.pocket(case, s3d.rect(RIB_THICKNESS, rib_recess_width), depth=RIB_HEIGHT, on=case.face("bottom"))