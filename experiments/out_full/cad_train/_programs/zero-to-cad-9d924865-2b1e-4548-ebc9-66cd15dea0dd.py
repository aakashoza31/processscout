import sand3d as s3d

TOTAL_LENGTH = 100.0
TOTAL_WIDTH = 30.0
BASE_THICKNESS = 8.0
STEP_HEIGHT = 12.0
STEP_WIDTH = 20.0
POCKET_WIDTH = 12.0
POCKET_LENGTH = 60.0
POCKET_DEPTH = 10.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 40.0
MOUNT_HOLE_OFFSET = 10.0

base = s3d.box("Parametric stepped base", TOTAL_WIDTH, TOTAL_LENGTH, BASE_THICKNESS)
step = s3d.at(s3d.box("Step", STEP_WIDTH, TOTAL_LENGTH, STEP_HEIGHT), z=BASE_THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="side")
s3d.fillet(step, FILLET_RADIUS, edges="side")
s3d.join(base, step)
pocket_profile = s3d.rect(POCKET_WIDTH, POCKET_LENGTH, r=FILLET_RADIUS)
s3d.pocket(base, pocket_profile, depth=POCKET_DEPTH, on=base.face("top"))
s3d.chamfer(base, CHAMFER_DISTANCE, angle=60)
holes = s3d.grid(2, 2, TOTAL_WIDTH - 2 * MOUNT_HOLE_OFFSET, TOTAL_LENGTH - MOUNT_HOLE_SPACING)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=holes)