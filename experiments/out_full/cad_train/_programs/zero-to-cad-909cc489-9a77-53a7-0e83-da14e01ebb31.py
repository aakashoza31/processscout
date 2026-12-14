import sand3d as s3d
import math

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BASE_THICKNESS = 10.0
STEP_LENGTH = 60.0
STEP_WIDTH = 30.0
STEP_HEIGHT = 12.0
HOLE_DIAMETER = 8.0
HOLE_OFFSET_X = 0.0
HOLE_OFFSET_Y = 0.0
CHAMFER_DISTANCE = 1.0
MOLD_CAVITY_DEPTH = 6.0
CAVITY_MARGIN = 4.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 6.0

part = s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BASE_THICKNESS)
step = s3d.at(s3d.box("Step", STEP_LENGTH, STEP_WIDTH, STEP_HEIGHT), z=BASE_THICKNESS)
s3d.join(part, step)
s3d.hole(part, HOLE_DIAMETER, on=(HOLE_OFFSET_X, HOLE_OFFSET_Y))
s3d.chamfer(part, CHAMFER_DISTANCE)

cavity_profile = s3d.rect(BLOCK_LENGTH - 2 * CAVITY_MARGIN, BLOCK_WIDTH - 2 * CAVITY_MARGIN)
cavity_frame = s3d.Frame((0, 0, BASE_THICKNESS / 2), normal=(0, 0, -1))
cavity = s3d.extrude("Underside cavity", cavity_profile, MOLD_CAVITY_DEPTH, taper=5, on=cavity_frame)
s3d.cut(part, cavity)

px = BLOCK_LENGTH / 2 - MOUNT_HOLE_OFFSET - MOUNT_HOLE_DIA / 2
py = BLOCK_WIDTH / 2 - MOUNT_HOLE_OFFSET - MOUNT_HOLE_DIA / 2
s3d.hole(part, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * px, 2 * py))