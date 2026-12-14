import sand3d as s3d

BASE_RADIUS = 10
BASE_THICKNESS = 2
BASE_BOTTOM = 25
SHOULDER_RADIUS = 4.5
SHOULDER_HEIGHT = 1
POST_RADIUS = 3.9
POST_HEIGHT = 6.9
EDGE_ROUND = 1
CUT_EDGE_ROUND = 0.4
CUT_LEFT_X = -0.1
CUT_RIGHT_X = 5.14
CUT_TOP_Y = 5.7
CUT_BOTTOM_RIGHT_Y = -5.31
CUT_BOTTOM_LEFT_Y = -5.61
CUT_DEPTH = 11
CUT_PLANE_OFFSET = 1

base = s3d.cylinder("Base", BASE_RADIUS * 2, BASE_THICKNESS)
s3d.fillet(base, EDGE_ROUND, edges="top bottom")
shoulder = s3d.at(s3d.cylinder("Shoulder", SHOULDER_RADIUS * 2, SHOULDER_HEIGHT), z=BASE_THICKNESS)
post = s3d.at(s3d.cylinder("Post", POST_RADIUS * 2, POST_HEIGHT), z=BASE_THICKNESS + SHOULDER_HEIGHT)
s3d.join(base, shoulder, post)
cut_plane_z = BASE_THICKNESS + SHOULDER_HEIGHT + POST_HEIGHT + CUT_PLANE_OFFSET
cut_profile = s3d.poly([
    (CUT_LEFT_X, CUT_TOP_Y),
    (CUT_RIGHT_X, CUT_TOP_Y),
    (CUT_RIGHT_X, CUT_BOTTOM_RIGHT_Y),
    (CUT_LEFT_X, CUT_BOTTOM_LEFT_Y),
])
cutter = s3d.at(s3d.extrude("Side cut", cut_profile, CUT_DEPTH), z=cut_plane_z - CUT_DEPTH / 2)
s3d.cut(base, cutter)
s3d.soften(base, CUT_EDGE_ROUND, angle=30)