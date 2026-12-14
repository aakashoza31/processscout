import sand3d as s3d
OUTER_RADIUS = 45.0
INNER_RADIUS = 30.0
HOUSING_HEIGHT = 70.0
FILLET_RADIUS = 4.0
CHAMFER_DIST = 2.0
KEYWAY_WIDTH = 10.0
KEYWAY_DEPTH = 6.0
KEYWAY_POSITION = 30.0
SPLINE_BASE_RADIUS = INNER_RADIUS
SPLINE_MOD = 2.0
SPLINE_POINTS = 6

housing = s3d.extrude("housing", s3d.circle(OUTER_RADIUS * 2), HOUSING_HEIGHT)
s3d.fillet(housing, FILLET_RADIUS, edges="top bottom")
s3d.hole(housing, INNER_RADIUS * 2)
# Alternating outer and inner vertices of the six-lobed spline profile, in the XY plane.
profile_points = [(32, 0), (14, 24.25), (-16, 27.71), (-28, 0), (-16, -27.71), (14, -24.25)]
spline = s3d.extrude("spline", s3d.poly(profile_points), HOUSING_HEIGHT)
spline = s3d.at(spline, z=HOUSING_HEIGHT / 2)
s3d.chamfer(spline, CHAMFER_DIST, edges="top")
s3d.join(housing, spline)
keyway = s3d.box("keyway", KEYWAY_DEPTH, HOUSING_HEIGHT + 2 * FILLET_RADIUS, KEYWAY_WIDTH)
keyway = s3d.at(keyway, x=OUTER_RADIUS - KEYWAY_DEPTH / 2, y=-(HOUSING_HEIGHT + 2 * FILLET_RADIUS) / 2, z=KEYWAY_POSITION + HOUSING_HEIGHT / 2)
s3d.cut(housing, keyway)