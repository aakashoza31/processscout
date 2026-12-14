import sand3d as s3d
import math
HEX_X = 3.97
HEX_Y = 2.29
HEX_RADIUS = 4.58
HEX_DEPTH = 2.794
SHOULDER_RADIUS = 3.81
SHOULDER_DEPTH = 2.794
SHAFT_RADIUS = 3.175
SHAFT_DEPTH = 5.08
BACK_RADIUS = 3.56
BACK_DEPTH = 1.27
TAPER_START_RADIUS = 3.22
TAPER_DEPTH = 7.62
DRAFT_ANGLE = 8
OVERLAP = 0.001
hex_profile = s3d.poly([(HEX_X, HEX_Y), (0, HEX_RADIUS), (-HEX_X, HEX_Y), (-HEX_X, -HEX_Y), (0, -HEX_RADIUS), (HEX_X, -HEX_Y)])
base = s3d.extrude("Hex", hex_profile, HEX_DEPTH)
shoulder = s3d.at(s3d.cylinder("Shoulder", SHOULDER_RADIUS * 2, SHOULDER_DEPTH + OVERLAP), z=HEX_DEPTH - OVERLAP)
shaft = s3d.at(s3d.cylinder("Shaft", SHAFT_RADIUS * 2, SHAFT_DEPTH + OVERLAP), z=HEX_DEPTH + SHOULDER_DEPTH - OVERLAP)
back = s3d.at(s3d.cylinder("Back collar", BACK_RADIUS * 2, BACK_DEPTH + OVERLAP), z=-BACK_DEPTH)
taper = s3d.at(s3d.extrude("Taper", s3d.circle(TAPER_START_RADIUS * 2), TAPER_DEPTH + OVERLAP, taper=DRAFT_ANGLE), z=-BACK_DEPTH-TAPER_DEPTH)
s3d.join(base, shoulder, shaft, back, taper)