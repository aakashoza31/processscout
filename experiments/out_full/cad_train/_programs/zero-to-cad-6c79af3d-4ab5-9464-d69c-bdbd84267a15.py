import sand3d as s3d
import math

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICK_START = 12.0
ARM_THICK_END = 6.0
TAPER_LENGTH = 20.0
BOLT_DIAMETER = 6.0
BOLT_HEAD_DIAMETER = 10.0
BOLT_HEAD_DEPTH = 4.0
BOLT_SHANK_LENGTH = 30.0
HOLE_OFFSET_ALONG = 40.0
CHAMFER_SIZE = 1.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 4.0
RIB_LENGTH = 30.0

uniform_length = ARM_LENGTH - TAPER_LENGTH
taper_angle = math.degrees(math.atan((1 - ARM_THICK_END / ARM_THICK_START) / TAPER_LENGTH))
block = s3d.at(s3d.extrude("Arm", s3d.rect(ARM_WIDTH, ARM_THICK_START, chamfer=CHAMFER_SIZE), uniform_length), y=-4)
taper = s3d.at(s3d.extrude("Taper", s3d.rect(ARM_WIDTH, ARM_THICK_START, chamfer=CHAMFER_SIZE), TAPER_LENGTH, taper=taper_angle), y=-4, z=uniform_length)
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, RIB_LENGTH), x=ARM_WIDTH / 2 - RIB_THICKNESS / 2, y=ARM_THICK_START / 2 + RIB_HEIGHT / 2 - 4, z=uniform_length / 2)
s3d.join(block, taper, rib)
s3d.hole(block, BOLT_DIAMETER, on=s3d.Frame((0, 2, HOLE_OFFSET_ALONG), normal=(0, 1, 0)), depth=ARM_WIDTH + RIB_HEIGHT + BOLT_HEAD_DEPTH, csk=(BOLT_HEAD_DIAMETER, 2 * math.degrees(math.atan((BOLT_HEAD_DIAMETER - BOLT_DIAMETER) / (2 * BOLT_HEAD_DEPTH)))))