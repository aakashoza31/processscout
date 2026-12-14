import sand3d as s3d
import math

BOTTOM_HEIGHT = 81.28
LOWER_RADIUS = 9.271
SHOULDER_RADIUS = 12.446
SHOULDER_LOWER_Z = 25.4
SHOULDER_UPPER_Z = 53.34
NECK_START_Z = 58.42
NECK_END_Z = 69.85
DOME_BASE_Z = 77.55
DOME_RADIUS = 5.78
DOME_TOP_Z = 81.28
FILLET_RADIUS = 1.27
FILLET_CENTER_Z = 24.13
CUT_DEPTH = 3.175

body_profile = s3d.poly([
    (LOWER_RADIUS, 0),
    (LOWER_RADIUS, 22.86),
    s3d.arc(center=(LOWER_RADIUS, FILLET_CENTER_Z), r=FILLET_RADIUS, start=180, end=360),
    (SHOULDER_RADIUS, SHOULDER_LOWER_Z),
    (SHOULDER_RADIUS, SHOULDER_UPPER_Z),
    (LOWER_RADIUS, NECK_START_Z),
    (LOWER_RADIUS, NECK_END_Z),
    (DOME_RADIUS, DOME_BASE_Z),
    s3d.arc(center=(0, DOME_TOP_Z - DOME_RADIUS), r=DOME_RADIUS, start=0, end=90),
    (0, DOME_TOP_Z),
    (0, 0),
])
body = s3d.revolve("RevolvedBody", body_profile)
cutter_profile = s3d.poly([
    (0, DOME_TOP_Z),
    s3d.arc(center=(0, DOME_BASE_Z), r=DOME_RADIUS, start=0, end=180),
    (DOME_RADIUS, DOME_BASE_Z),
    (0, DOME_BASE_Z),
])
cutter = s3d.extrude("TopCut", cutter_profile, CUT_DEPTH, on=s3d.Frame((0, CUT_DEPTH / 2, 0), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.cut(body, cutter)