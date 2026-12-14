import sand3d as s3d
import math

PLUG_LENGTH = 70.0
PLUG_WIDTH = 30.0
PLUG_HEIGHT = 30.0
FILLET_RADIUS = 5.0
ARC_CUT_RADIUS = 12.0
HOLE_DIAMETER = 4.0
HOLE_PATTERN_COUNT = 8
HOLE_PATTERN_RADIUS = 25.0
HOLE_PATTERN_START_ANGLE = 20.0
HOLE_PATTERN_SWEEP_ANGLE = 120.0
CHAMFER_DISTANCE = 2.0

# Circumcircle of (length-fillet, 0), (length, fillet), and (length, height/2).
ARC_CENTER = (-FILLET_RADIUS, PLUG_HEIGHT / 3)
ARC_RADIUS = math.sqrt(PLUG_LENGTH**2 + (PLUG_HEIGHT / 3)**2)
ARC_START = math.degrees(math.atan2(-PLUG_HEIGHT / 3, PLUG_LENGTH))
ARC_END = math.degrees(math.atan2(PLUG_HEIGHT / 2 - PLUG_HEIGHT / 3, PLUG_LENGTH + FILLET_RADIUS))
PROFILE_ARC = s3d.arc(center=ARC_CENTER, r=ARC_RADIUS, start=ARC_START, end=ARC_END)
body = s3d.extrude("Plug", s3d.poly([(0, 0), (PLUG_LENGTH - FILLET_RADIUS, 0), PROFILE_ARC, (0, PLUG_HEIGHT / 2)]), PLUG_WIDTH)
# Centre the actual arc-profile bounds on X and the extrusion on Y.
PROFILE_X_CENTER = 32.855
body = s3d.at(body, x=-PROFILE_X_CENTER, y=-PLUG_HEIGHT / 4)
s3d.chamfer(body, CHAMFER_DISTANCE, angle=30)
# Only the first angular array position lies within the side face.
HOLE_ANGLE = math.radians(HOLE_PATTERN_START_ANGLE)
HOLE_X = PLUG_LENGTH / 2 + HOLE_PATTERN_RADIUS * math.cos(HOLE_ANGLE) - PROFILE_X_CENTER
HOLE_Z = PLUG_WIDTH / 2 + HOLE_PATTERN_RADIUS * math.sin(HOLE_ANGLE)
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((HOLE_X, PLUG_HEIGHT / 4, HOLE_Z), normal=(0, 1, 0)))