import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 10.0
RUNNER_WIDTH = 12.0
RUNNER_DEPTH = 6.0
RUNNER_LENGTH = 70.0
RUNNER_OFFSET_FROM_FRONT = 15.0
LOCK_TAB_LENGTH = 18.0
LOCK_TAB_WIDTH = 8.0
LOCK_TAB_HEIGHT = 4.0
CHAMFER_SIZE = 0.8
BORE_DIAMETER = 6.0

runner_y = -PLATE_WIDTH / 2 + RUNNER_OFFSET_FROM_FRONT + RUNNER_WIDTH / 2
tab_y = -PLATE_WIDTH / 2 + RUNNER_OFFSET_FROM_FRONT - LOCK_TAB_WIDTH / 2
plate = s3d.box("BasePlate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
runner_tool = s3d.at(s3d.extrude("RunnerCutter", s3d.rect(RUNNER_LENGTH, RUNNER_WIDTH), RUNNER_DEPTH), y=runner_y, z=PLATE_THICKNESS - RUNNER_DEPTH)
plate = s3d.cut(plate, runner_tool)
tab_base = s3d.at(s3d.extrude("LockTabBase", s3d.rect(LOCK_TAB_LENGTH, LOCK_TAB_WIDTH), LOCK_TAB_HEIGHT - CHAMFER_SIZE), y=tab_y, z=PLATE_THICKNESS)
tab_top = s3d.at(s3d.extrude("LockTabTop", s3d.rect(LOCK_TAB_LENGTH - 2 * CHAMFER_SIZE, LOCK_TAB_WIDTH - 2 * CHAMFER_SIZE), CHAMFER_SIZE), y=tab_y, z=PLATE_THICKNESS + LOCK_TAB_HEIGHT - CHAMFER_SIZE)
tab = s3d.join(tab_base, tab_top)
plate = s3d.join(plate, tab)
s3d.hole(plate, BORE_DIAMETER, on=(0, tab_y), csk=(BORE_DIAMETER + 2 * CHAMFER_SIZE, 90))