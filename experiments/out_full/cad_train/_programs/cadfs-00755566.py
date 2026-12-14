import sand3d as s3d
import math

RADIUS = 4.7625
NOTCH_HALF_WIDTH = 1.27
NOTCH_BOTTOM_Y = 2.54
EXTRUSION_DEPTH = 38.1

endpoint_angle = 90 + math.degrees(math.asin(NOTCH_HALF_WIDTH / RADIUS))
profile = s3d.poly([
    s3d.arc(center=(0, 0), r=RADIUS, start=endpoint_angle, end=360 + 90 - math.degrees(math.asin(NOTCH_HALF_WIDTH / RADIUS))),
    (NOTCH_HALF_WIDTH, NOTCH_BOTTOM_Y),
    (-NOTCH_HALF_WIDTH, NOTCH_BOTTOM_Y),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)