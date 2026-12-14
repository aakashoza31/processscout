import sand3d as s3d

BASE_HALF_X = 36.27
BASE_HALF_Y = 64.16
BASE_DEPTH = 13.0
CUT_DEPTH = 8.0
CUT_FLOOR_Z = BASE_DEPTH - CUT_DEPTH
X_LEFT = -17.27
X_INNER_LEFT = -6.94
X_INNER_RIGHT = 3.06
X_FAR_LEFT = -27.27
Y_TOP = 47.16
Y_UPPER = 24.36
Y_MID = 4.36
Y_CURVE_START = -30.834
Y_CURVE_END = -38.0

base = s3d.box("ParametricBase", 2 * BASE_HALF_X, 2 * BASE_HALF_Y, BASE_DEPTH)
left_region = s3d.poly([(X_FAR_LEFT, Y_MID), (X_LEFT, Y_MID), (X_LEFT, Y_UPPER), (X_FAR_LEFT, Y_UPPER)])
upper_region = s3d.poly([(X_LEFT, Y_UPPER), (X_INNER_LEFT, Y_UPPER), (X_INNER_LEFT, Y_TOP), (X_LEFT, Y_TOP)])
central_region = s3d.poly([(X_INNER_LEFT, Y_MID), (X_INNER_RIGHT, Y_MID), (X_INNER_RIGHT, Y_UPPER), (X_INNER_LEFT, Y_UPPER)])
# Hundredth-millimetre coordinates of the sampled quadratic curves and the adjoining lower-outline corners.
OUTER_CURVE_POINTS = [(X_LEFT, Y_CURVE_START), (-6.65, -44.68), (9.47, Y_CURVE_END)]
INNER_CURVE_POINTS = [(0.52, -32.83), (-3.98, -34.70), (X_INNER_LEFT, -30.83)]
LOWER_OUTLINE_CORNERS = [(17.64, -23.85), (8.69, -18.68)]
curved_region = s3d.poly([
    (X_LEFT, Y_MID),
    (X_LEFT, Y_CURVE_START),
    s3d.spline(OUTER_CURVE_POINTS),
    *LOWER_OUTLINE_CORNERS,
    s3d.spline(INNER_CURVE_POINTS),
    (X_INNER_LEFT, Y_MID)
])
left_cut = s3d.at(s3d.extrude("left_cut", left_region, CUT_DEPTH + 1), z=CUT_FLOOR_Z)
upper_cut = s3d.at(s3d.extrude("upper_cut", upper_region, CUT_DEPTH + 1), z=CUT_FLOOR_Z)
central_cut = s3d.at(s3d.extrude("central_cut", central_region, CUT_DEPTH + 1), z=CUT_FLOOR_Z)
curved_cut = s3d.at(s3d.extrude("curved_cut", curved_region, CUT_DEPTH + 1), z=CUT_FLOOR_Z)
s3d.cut(base, left_cut, upper_cut, central_cut, curved_cut)