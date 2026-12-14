import sand3d as s3d
import math

ARM_LENGTH = 80
SHOULDER_LENGTH = 15
SHOULDER_WIDTH = 30
SHOULDER_THICKNESS = 12
ARM_WIDTH_START = 20
ARM_THICKNESS = 10
ARM_WIDTH_END = 12
HOLE_DIA = 5
COUNTERSINK_DIA = 8
COUNTERSINK_ANGLE = 82
CHAMFER_SIZE = 1
HOLE_COUNT = 6

shoulder = s3d.extrude("shoulder", s3d.rect(SHOULDER_WIDTH, SHOULDER_THICKNESS, chamfer=CHAMFER_SIZE), SHOULDER_LENGTH)
section_start = s3d.at(s3d.rect(ARM_WIDTH_START, ARM_THICKNESS, chamfer=CHAMFER_SIZE), z=SHOULDER_LENGTH)
section_end = s3d.at(s3d.rect(ARM_WIDTH_END, ARM_THICKNESS, chamfer=CHAMFER_SIZE), z=ARM_LENGTH)
arm = s3d.loft("arm", section_start, section_end)
part = s3d.join(shoulder, arm)
hole_frames = s3d.grid(1, HOLE_COUNT, 0, (ARM_LENGTH - SHOULDER_LENGTH) / (HOLE_COUNT - 1), on=s3d.Frame((0, ARM_THICKNESS / 2, (ARM_LENGTH + SHOULDER_LENGTH) / 2), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.hole(part, HOLE_DIA, depth=ARM_THICKNESS, csk=(COUNTERSINK_DIA, COUNTERSINK_ANGLE), on=hole_frames)