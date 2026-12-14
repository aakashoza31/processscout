import sand3d as s3d

BLOCK_LENGTH = 100.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 30.0
STEP_COUNT = 3
STEP_HEIGHT = 5.0
BASE_DIAMETER = 20.0
DIAMETER_INCREMENT = 8.0
CHAMFER_DIST = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0


def boss():
    lower = s3d.cylinder("lower_step", BASE_DIAMETER, STEP_HEIGHT)
    middle = s3d.at(s3d.cylinder("middle_step", BASE_DIAMETER - DIAMETER_INCREMENT, STEP_HEIGHT), z=STEP_HEIGHT)
    upper = s3d.at(s3d.cylinder("upper_step", BASE_DIAMETER - 2 * DIAMETER_INCREMENT, STEP_HEIGHT - CHAMFER_DIST), z=2 * STEP_HEIGHT)
    bevel = s3d.at(s3d.cone("top_bevel", BASE_DIAMETER - 2 * DIAMETER_INCREMENT, CHAMFER_DIST, d2=BASE_DIAMETER - 2 * STEP_HEIGHT - DIAMETER_INCREMENT), z=3 * STEP_HEIGHT - CHAMFER_DIST)
    return s3d.join(lower, middle, upper, bevel)

block = s3d.box("SteppedMountingBlock", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
stands = s3d.at(boss(), on=s3d.grid(3, 2, BLOCK_LENGTH / 4, BLOCK_WIDTH / 3), z=BLOCK_HEIGHT / 2)
s3d.join(block, stands)
s3d.hole(block, MOUNT_HOLE_DIAMETER, depth=BLOCK_HEIGHT + 1.0, on=s3d.grid(2, 2, BLOCK_LENGTH - 2 * MOUNT_HOLE_OFFSET, BLOCK_WIDTH - 2 * MOUNT_HOLE_OFFSET))