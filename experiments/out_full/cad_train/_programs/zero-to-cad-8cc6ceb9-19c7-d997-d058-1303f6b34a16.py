import sand3d as s3d
import math

CLAMP_LENGTH = 80
CLAMP_WIDTH = 40
CLAMP_THICKNESS = 12
CAVITY_WIDTH = 30
CAVITY_DEPTH = 10
RIB_LENGTH = CLAMP_LENGTH - 10
RIB_THICKNESS = 5
RIB_HEIGHT = 4
PILOT_HOLE_DIAMETER = 4
CHAMFER_DISTANCE = 1.5
ARC_OFFSET = 5

base = s3d.extrude("clamp_base", s3d.rect(CLAMP_LENGTH, CLAMP_WIDTH, chamfer=CHAMFER_DISTANCE), CLAMP_THICKNESS)
cavity_profile = s3d.poly([
    (-CAVITY_WIDTH / 2, -CAVITY_DEPTH / 2),
    (CAVITY_WIDTH / 2, -CAVITY_DEPTH / 2),
    s3d.arc(center=(17.5, 0), r=math.sqrt(31.25), start=-116.57, end=116.57),
    (-CAVITY_WIDTH / 2, CAVITY_DEPTH / 2),
])
cavity = s3d.extrude("cavity_cutter", cavity_profile, CLAMP_THICKNESS)
s3d.cut(base, cavity)