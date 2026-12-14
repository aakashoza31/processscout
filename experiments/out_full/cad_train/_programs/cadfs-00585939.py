import sand3d as s3d
import math

HALF_WIDTH = 7.65
ARC_END_X = 7.25
ARC_END_Y = 4.78
ARC_MID_X = 4.1
ARC_MID_Y = 1.98
SHOULDER_X = 5.25
SHOULDER_Y = -3.68
BOTTOM_Y = -4.78
DEPTH = 15
OFFSET = 25.4

p1 = (ARC_END_X, ARC_END_Y)
pm = (ARC_MID_X, ARC_MID_Y)
p2 = (-ARC_END_X, ARC_END_Y)
d = 2 * (p1[0] * (pm[1] - p2[1]) + pm[0] * (p2[1] - p1[1]) + p2[0] * (p1[1] - pm[1]))
cx = ((p1[0] ** 2 + p1[1] ** 2) * (pm[1] - p2[1]) + (pm[0] ** 2 + pm[1] ** 2) * (p2[1] - p1[1]) + (p2[0] ** 2 + p2[1] ** 2) * (p1[1] - pm[1])) / d
cy = ((p1[0] ** 2 + p1[1] ** 2) * (p2[0] - pm[0]) + (pm[0] ** 2 + pm[1] ** 2) * (p1[0] - p2[0]) + (p2[0] ** 2 + p2[1] ** 2) * (pm[0] - p1[0])) / d
radius = math.hypot(p1[0] - cx, p1[1] - cy)
a_start = math.degrees(math.atan2(p1[1] - cy, p1[0] - cx))
a_end = math.degrees(math.atan2(p2[1] - cy, p2[0] - cx))
if a_end > a_start:
    a_end -= 360
profile = s3d.poly([
    (0, BOTTOM_Y), (SHOULDER_X, BOTTOM_Y), (SHOULDER_X, SHOULDER_Y),
    (HALF_WIDTH, SHOULDER_Y), (HALF_WIDTH, ARC_END_Y), (ARC_END_X, ARC_END_Y),
    s3d.arc(center=(cx, cy), r=radius, start=a_start, end=a_end),
    (-HALF_WIDTH, ARC_END_Y), (-HALF_WIDTH, SHOULDER_Y),
    (-SHOULDER_X, SHOULDER_Y), (-SHOULDER_X, BOTTOM_Y)
])
part = s3d.extrude("ProfileExtrusion", profile, DEPTH)