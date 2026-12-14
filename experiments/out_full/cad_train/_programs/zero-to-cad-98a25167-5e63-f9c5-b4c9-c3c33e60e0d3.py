import sand3d as s3d
BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BASE_THICKNESS = 10.0
STEP_THICKNESS = 6.0
STEP_LENGTH = 60.0
STEP_WIDTH = 40.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
CHAMFER_DIST = 1.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 8.0
RIB_SPACING = 12.0
RIB_OVERLAP = 0.5
POCKET_LENGTH = 30.0
POCKET_WIDTH = 15.0
POCKET_DEPTH = 2.0
base = s3d.extrude("Base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH), BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, edges="side")
step = s3d.extrude("Step", s3d.rect(STEP_LENGTH, STEP_WIDTH), STEP_THICKNESS)
s3d.chamfer(step, CHAMFER_DIST, edges="side")
step = s3d.at(step, z=BASE_THICKNESS)
s3d.join(base, step)
s3d.hole(base, HOLE_DIAMETER, on=[(-HOLE_SPACING / 2, 0), (HOLE_SPACING / 2, 0), (0, HOLE_SPACING / 2)])
s3d.pocket(base, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=base.face("top"))
rib_left = s3d.at(s3d.box("Left rib", RIB_SPACING, RIB_THICKNESS, RIB_HEIGHT), x=BLOCK_LENGTH / 2 - RIB_OVERLAP + RIB_SPACING / 2, z=BASE_THICKNESS - BASE_THICKNESS / 1000.0)
rib_right = s3d.at(s3d.box("Right rib", RIB_SPACING, RIB_THICKNESS, RIB_HEIGHT), x=-BLOCK_LENGTH / 2 + RIB_OVERLAP - RIB_SPACING / 2, z=BASE_THICKNESS - BASE_THICKNESS / 1000.0)
s3d.join(base, rib_left, rib_right)