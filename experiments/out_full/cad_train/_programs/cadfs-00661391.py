import sand3d as s3d

HALF_WIDTH = 29.97
HALF_HEIGHT = 75.06
BODY_DEPTH = 30.0
WINDOW_HALF_WIDTH = 14.97
WINDOW_SILL = 14.8
WINDOW_SHOULDER = 31.56
WINDOW_TOP = 54.12
ARC_MID_X = 10.89
ARC_MID_Y = 45.1
CUT_DEPTH = 31.0
RIB_BOTTOM = 5.67
RIB_TOP = 8.59
RIB_DEPTH = 5.0

body = s3d.extrude("Body", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT), BODY_DEPTH)
right_arch = s3d.spline([(WINDOW_HALF_WIDTH, WINDOW_SHOULDER), (ARC_MID_X, ARC_MID_Y), (0, WINDOW_TOP)])
left_arch = s3d.spline([(0, WINDOW_TOP), (-ARC_MID_X, ARC_MID_Y), (-WINDOW_HALF_WIDTH, WINDOW_SHOULDER)])
window = s3d.poly([(-WINDOW_HALF_WIDTH, WINDOW_SILL), (WINDOW_HALF_WIDTH, WINDOW_SILL), (WINDOW_HALF_WIDTH, WINDOW_SHOULDER), right_arch, left_arch, (-WINDOW_HALF_WIDTH, WINDOW_SHOULDER)])
window_tool = s3d.at(s3d.extrude("Window cutter", window, CUT_DEPTH, both=True), z=BODY_DEPTH / 2)
s3d.cut(body, window_tool)
rib = s3d.at(s3d.extrude("Rib", s3d.rect(2 * HALF_WIDTH, RIB_TOP - RIB_BOTTOM), RIB_DEPTH), y=(RIB_TOP + RIB_BOTTOM) / 2, z=BODY_DEPTH)
s3d.join(body, rib)