import sand3d as s3d
import math

BASE_RADIUS = 31.0
OUTER_RADIUS = 33.5
ROOT_RADIUS = 31.0
TOOTH_COUNT = 70
TOOTH_TIP_HALF_WIDTH = 0.5
THICKNESS = 3.0
LARGE_HOLE_RADIUS = 9.0
LARGE_HOLE_OFFSET = 13.02
SMALL_HOLE_RADIUS = 4.31
SMALL_HOLE_OFFSET = 23.6
HALF_STEP = 1.3
CROSS_EXTENT = 2.6
PITCH = 360 / TOOTH_COUNT
TOOTH_TIP_Y = (OUTER_RADIUS**2 - TOOTH_TIP_HALF_WIDTH**2)**0.5

plate = s3d.cylinder("root plate", ROOT_RADIUS * 2, THICKNESS)
tooth = s3d.extrude("tooth", s3d.poly([(-0.8, 30.5), (-TOOTH_TIP_HALF_WIDTH, TOOTH_TIP_Y), (TOOTH_TIP_HALF_WIDTH, TOOTH_TIP_Y), (0.8, 30.5)]), THICKNESS)
teeth = s3d.at(tooth, on=s3d.ring(TOOTH_COUNT, 0, start=90))
s3d.join(plate, teeth)
s3d.hole(plate, LARGE_HOLE_RADIUS * 2, on=s3d.ring(4, LARGE_HOLE_OFFSET * 2**0.5, start=45))
s3d.hole(plate, SMALL_HOLE_RADIUS * 2, on=s3d.ring(4, SMALL_HOLE_OFFSET, start=0))
cross = s3d.poly([(-HALF_STEP, CROSS_EXTENT), (0, CROSS_EXTENT), (0, HALF_STEP), (HALF_STEP, HALF_STEP), (HALF_STEP, 0), (CROSS_EXTENT, 0), (CROSS_EXTENT, -HALF_STEP), (HALF_STEP, -HALF_STEP), (HALF_STEP, -CROSS_EXTENT), (0, -CROSS_EXTENT), (0, -HALF_STEP), (-HALF_STEP, -HALF_STEP), (-HALF_STEP, 0), (-CROSS_EXTENT, 0), (-CROSS_EXTENT, HALF_STEP), (-HALF_STEP, HALF_STEP)])
cutter = s3d.extrude("cross cutter", cross, THICKNESS + 2)
s3d.at(cutter, z=-1)
s3d.cut(plate, cutter)