import sand3d as s3d

LARGE_CENTER_X = -79.33
SMALL_CENTER_X = 130.12
LARGE_RADIUS = 76.2
SMALL_RADIUS = 25.4
OUTER_DEPTH = 76.2
INNER_LARGE_RADIUS = 66.675
INNER_SMALL_RADIUS = 15.875
INNER_CUT_DEPTH = 50.8
WALL_THICKNESS = 2.54
FILLET_RADIUS = 5.08
# Tangency points of the web, shifted left by the original bounding-box centre (79.33 mm).
WEB_OUTLINE = [(-60.85, 73.92), (136.28, 24.64), (136.28, -24.64), (-60.85, -73.92)]

body = s3d.at(s3d.cylinder("HollowTaperedBody", LARGE_RADIUS * 2, OUTER_DEPTH), x=LARGE_CENTER_X)
small = s3d.at(s3d.cylinder("SmallOuter", SMALL_RADIUS * 2, OUTER_DEPTH), x=SMALL_CENTER_X)
web = s3d.extrude("ConnectingWeb", s3d.poly(WEB_OUTLINE), OUTER_DEPTH)
s3d.join(body, small, web)
large_bore = s3d.at(s3d.cylinder("LargeInnerCutter", INNER_LARGE_RADIUS * 2, INNER_CUT_DEPTH + WALL_THICKNESS), x=LARGE_CENTER_X, z=OUTER_DEPTH - INNER_CUT_DEPTH)
small_bore = s3d.at(s3d.cylinder("SmallInnerCutter", INNER_SMALL_RADIUS * 2, INNER_CUT_DEPTH + WALL_THICKNESS), x=SMALL_CENTER_X, z=OUTER_DEPTH - INNER_CUT_DEPTH)
s3d.cut(body, large_bore, small_bore)
s3d.chamfer(body, FILLET_RADIUS, edges="all", angle=30)
