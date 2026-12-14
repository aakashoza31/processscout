import sand3d as s3d

HALF_WIDTH = 20.0
BASE_HEIGHT = 3.0
SHOULDER_X = 14.14
SHOULDER_TOP = 22.14
CENTER_ROOF_HEIGHT = 8.0
LENGTH = 200.0
CUT_Y = -176.26
HEX_RADIUS = 6.06
HEX_DEPTH = 25.0
BORE_RADIUS = 2.75
BORE_DEPTH = 25.0

section = s3d.poly([(-HALF_WIDTH, 0.0), (HALF_WIDTH, 0.0), (HALF_WIDTH, BASE_HEIGHT), (SHOULDER_X, BASE_HEIGHT), (SHOULDER_X, SHOULDER_TOP), (0.0, CENTER_ROOF_HEIGHT), (-SHOULDER_X, SHOULDER_TOP), (-SHOULDER_X, BASE_HEIGHT), (-HALF_WIDTH, BASE_HEIGHT)])
body = s3d.extrude("MainBody", section, LENGTH, on=s3d.Frame((0, 0, 0), normal=(0, -1, 0), up=(0, 0, 1)))
hex_profile = s3d.polygon(6, HEX_RADIUS * 2)
s3d.pocket(body, hex_profile, depth=HEX_DEPTH, on=s3d.Frame((0, CUT_Y, CENTER_ROOF_HEIGHT), normal=(0, 0, -1), up=(1, 0, 0)))
s3d.hole(body, BORE_RADIUS * 2, depth=BORE_DEPTH, on=s3d.Frame((0, CUT_Y, CENTER_ROOF_HEIGHT - HEX_DEPTH), normal=(0, 0, -1), up=(1, 0, 0)))