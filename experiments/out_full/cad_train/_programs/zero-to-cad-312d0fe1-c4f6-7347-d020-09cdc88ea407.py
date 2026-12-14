import sand3d as s3d
import math

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
BORE_DIA_STEP1 = 15.0
BORE_DIA_STEP2 = 30.0
BORE_DEPTH_STEP1 = 12.0
BORE_DEPTH_STEP2 = 8.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 30.0
MOUNT_HOLE_OFFSET = 10.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 10.0
RIB_SPACING = 20.0
CSK_DIAMETER = 45.0
CSK_ANGLE = 2.0

cutter_extra_depth = CHAMFER_DIST + 1.0
countersink_depth = (CSK_DIAMETER - MOUNT_HOLE_DIA) / 2 / math.tan(math.radians(CSK_ANGLE))
base = s3d.extrude("part", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, chamfer=CHAMFER_DIST), BLOCK_HEIGHT, taper=CHAMFER_DIST / BLOCK_HEIGHT)
s3d.hole(base, BORE_DIA_STEP2, depth=BORE_DEPTH_STEP2 + cutter_extra_depth, on=(0, 0, BLOCK_HEIGHT))
s3d.hole(base, BORE_DIA_STEP1, depth=BORE_DEPTH_STEP1 + BORE_DEPTH_STEP2 + cutter_extra_depth, on=(0, 0, BLOCK_HEIGHT))
s3d.hole(base, MOUNT_HOLE_DIA, depth=BLOCK_WIDTH + 2 * cutter_extra_depth, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).turn(rx=90))
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, MOUNT_HOLE_OFFSET * 2, MOUNT_HOLE_OFFSET * 2).move(z=BLOCK_HEIGHT))
csk_tool = s3d.cone("countersink", CSK_DIAMETER, countersink_depth, d2=MOUNT_HOLE_DIA)
csk_tool = s3d.at(csk_tool, z=BLOCK_HEIGHT - countersink_depth)
s3d.cut(base, s3d.at(csk_tool, on=s3d.grid(2, 2, MOUNT_HOLE_OFFSET * 2, MOUNT_HOLE_OFFSET * 2)))
