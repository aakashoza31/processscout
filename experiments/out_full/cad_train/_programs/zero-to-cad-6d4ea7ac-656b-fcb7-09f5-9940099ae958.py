import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_LENGTH = 60.0
BASE_HEIGHT = 15.0
WALL_THICKNESS = 3.0
STEP_WIDTH = 5.0
STEP_HEIGHT = 8.0
THROUGH_HOLE_DIAMETER = 12.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET_Y = 20.0
CHAMFER_SIZE = 0.8
RIB_WIDTH = 8.0
RIB_LENGTH = 30.0
RIB_THICKNESS = 2.0
RIB_SPACING = 20.0

base = s3d.extrude("base", s3d.rect(OVERALL_WIDTH, OVERALL_LENGTH, chamfer=CHAMFER_SIZE), BASE_HEIGHT)
shoulder = s3d.at(s3d.extrude("shoulder", s3d.rect(OVERALL_WIDTH + 2 * STEP_WIDTH, OVERALL_LENGTH + 2 * STEP_WIDTH, chamfer=CHAMFER_SIZE), STEP_HEIGHT), z=BASE_HEIGHT)
base = s3d.join(base, shoulder)
cavity = s3d.at(s3d.extrude("cavity", s3d.rect(OVERALL_WIDTH - 2 * WALL_THICKNESS, OVERALL_LENGTH - 2 * WALL_THICKNESS, chamfer=CHAMFER_SIZE), BASE_HEIGHT - WALL_THICKNESS), z=WALL_THICKNESS)
base = s3d.cut(base, cavity)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS), z=BASE_HEIGHT + STEP_HEIGHT - RIB_THICKNESS / 2)
x_ribs = s3d.at(s3d.copy(rib), on=s3d.grid(2, 1, 2 * RIB_SPACING))
y_ribs = s3d.at(s3d.copy(rib), on=s3d.grid(2, 1, 2 * RIB_SPACING).turn(rz=90))
base = s3d.join(base, x_ribs, y_ribs)
base = s3d.hole(base, THROUGH_HOLE_DIAMETER)
