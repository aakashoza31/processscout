import sand3d as s3d
import math

RADIUS = 50
ENDPOINT_X = 10.92
ENDPOINT_Y = 48.79
NOTCH_X = 0
NOTCH_Y = 37.88
DEPTH = 20

START_ANGLE = math.degrees(math.atan2(ENDPOINT_Y, -ENDPOINT_X))
END_ANGLE = math.degrees(math.atan2(ENDPOINT_Y, ENDPOINT_X)) + 360
profile = s3d.poly([(-ENDPOINT_X, ENDPOINT_Y), s3d.arc(center=(0, 0), r=RADIUS, start=START_ANGLE, end=END_ANGLE), (ENDPOINT_X, ENDPOINT_Y), (NOTCH_X, NOTCH_Y)])
part = s3d.extrude("ExtrudedSketch", profile, DEPTH)