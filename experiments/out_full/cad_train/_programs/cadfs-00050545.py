import sand3d as s3d
import math
TOOTH_COUNT = 20
THICKNESS = 5.0
ROOT_RADIUS = 18.79
TIP_RADIUS = 22.34
PITCH_ANGLE = 360 / TOOTH_COUNT
ROOT_HALF_ANGLE = PITCH_ANGLE / 2
TOOTH_ROOT_TRANSITION_ANGLE = 8.15
TOOTH_TIP_HALF_ANGLE = 1.83
TOOTH_CENTER_OFFSET = 4.5
root = s3d.extrude("ParametricGear", s3d.circle(ROOT_RADIUS * 2), THICKNESS)
a = math.radians(TOOTH_ROOT_TRANSITION_ANGLE)
b = math.radians(TOOTH_TIP_HALF_ANGLE)
tooth = s3d.extrude("tooth", s3d.poly([(ROOT_RADIUS * math.cos(-a), ROOT_RADIUS * math.sin(-a)), (TIP_RADIUS * math.cos(-b), TIP_RADIUS * math.sin(-b)), (TIP_RADIUS * math.cos(b), TIP_RADIUS * math.sin(b)), (ROOT_RADIUS * math.cos(a), ROOT_RADIUS * math.sin(a))]), THICKNESS)
teeth = s3d.at(tooth, on=s3d.ring(TOOTH_COUNT, 0, start=-TOOTH_CENTER_OFFSET))
s3d.join(root, teeth)
