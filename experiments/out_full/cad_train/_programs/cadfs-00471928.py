import sand3d as s3d

X_LEFT_END = -85.72
X_LEFT_BODY = -65.72
X_RIGHT_BODY = 232.28
X_RIGHT_END = 252.28
Y_LOWER_BODY = -10.91
Y_LOWER_EDGE = 1.09
Y_UPPER_EDGE = 69.09
Y_UPPER_BODY = 81.09
EXTRUSION_DEPTH = 19
CUT_DEPTH = 20
CUT_BAND = 6.5
CUT_GAP = 6
CUT_BAND_TOP = CUT_BAND + CUT_GAP

profile = s3d.poly([
    (X_LEFT_END, Y_UPPER_EDGE),
    (X_LEFT_END, Y_LOWER_EDGE),
    (X_LEFT_BODY, Y_LOWER_BODY),
    (X_RIGHT_BODY, Y_LOWER_BODY),
    (X_RIGHT_END, Y_LOWER_EDGE),
    (X_RIGHT_END, Y_UPPER_EDGE),
    (X_RIGHT_BODY, Y_UPPER_BODY),
    (X_LEFT_BODY, Y_UPPER_BODY),
])
part = s3d.extrude("parametric_plate", profile, EXTRUSION_DEPTH)
left_lower = s3d.box("left_lower_cutter", X_LEFT_BODY - X_LEFT_END, Y_UPPER_EDGE - Y_LOWER_EDGE, CUT_BAND)
left_lower = s3d.at(left_lower, x=(X_LEFT_END + X_LEFT_BODY) / 2, y=(Y_LOWER_EDGE + Y_UPPER_EDGE) / 2)
left_upper = s3d.box("left_upper_cutter", X_LEFT_BODY - X_LEFT_END, Y_UPPER_EDGE - Y_LOWER_EDGE, EXTRUSION_DEPTH - CUT_BAND_TOP)
left_upper = s3d.at(left_upper, x=(X_LEFT_END + X_LEFT_BODY) / 2, y=(Y_LOWER_EDGE + Y_UPPER_EDGE) / 2, z=CUT_BAND_TOP)
right_lower = s3d.box("right_lower_cutter", X_RIGHT_END - X_RIGHT_BODY, Y_UPPER_EDGE - Y_LOWER_EDGE, CUT_BAND)
right_lower = s3d.at(right_lower, x=(X_RIGHT_END + X_RIGHT_BODY) / 2, y=(Y_LOWER_EDGE + Y_UPPER_EDGE) / 2)
right_upper = s3d.box("right_upper_cutter", X_RIGHT_END - X_RIGHT_BODY, Y_UPPER_EDGE - Y_LOWER_EDGE, EXTRUSION_DEPTH - CUT_BAND_TOP)
right_upper = s3d.at(right_upper, x=(X_RIGHT_END + X_RIGHT_BODY) / 2, y=(Y_LOWER_EDGE + Y_UPPER_EDGE) / 2, z=CUT_BAND_TOP)
s3d.cut(part, left_lower, left_upper, right_lower, right_upper)