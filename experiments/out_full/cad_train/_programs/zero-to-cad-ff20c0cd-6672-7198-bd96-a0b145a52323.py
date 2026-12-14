import sand3d as s3d

CASE_LENGTH = 80.0
CASE_WIDTH = 50.0
CASE_HEIGHT = 20.0
WALL_THICKNESS = 2.0
CAM_LENGTH = 15.0
CAM_HEIGHT = 3.0
CHAMFER_DIST = 0.5
HOLE_DIAMETER = 3.0
HOLE_SPACING_X = 40.0
HOLE_SPACING_Y = 30.0

outer_profile = s3d.poly([(-CASE_LENGTH / 2 - CAM_LENGTH / 2, -CASE_WIDTH / 2), (CASE_LENGTH / 2 - CAM_LENGTH / 2, -CASE_WIDTH / 2), (CASE_LENGTH / 2 - CAM_LENGTH / 2, -CAM_HEIGHT / 2), (CASE_LENGTH / 2 + CAM_LENGTH / 2, -CAM_HEIGHT / 2), (CASE_LENGTH / 2 + CAM_LENGTH / 2, CAM_HEIGHT / 2), (CASE_LENGTH / 2 - CAM_LENGTH / 2, CAM_HEIGHT / 2), (CASE_LENGTH / 2 - CAM_LENGTH / 2, CASE_WIDTH / 2), (-CASE_LENGTH / 2 - CAM_LENGTH / 2, CASE_WIDTH / 2)])
inner_profile = s3d.rect(CASE_LENGTH - 2 * WALL_THICKNESS, CASE_WIDTH - 2 * WALL_THICKNESS)
case = s3d.extrude("case", outer_profile, CASE_HEIGHT)
cavity = s3d.at(s3d.extrude("cavity cutter", inner_profile, CASE_HEIGHT + 2 * WALL_THICKNESS), x=-CAM_LENGTH / 2, z=-WALL_THICKNESS)
s3d.cut(case, cavity)
s3d.chamfer(case, CHAMFER_DIST, edges="side")