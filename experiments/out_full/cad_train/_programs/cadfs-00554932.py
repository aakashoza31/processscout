import sand3d as s3d

FRAME_WIDTH = 6.0
FRAME_HEIGHT = 4.0
FRAME_DEPTH = 2.0
FRAME_WALL = 2.0
POST_RADIUS = 1.5
POST_HEIGHT = 10.0
POST_BASE_Z = FRAME_HEIGHT - FRAME_WALL / 2 + FRAME_WALL / 2
TOP_NOTCH_WIDTH = 1.1
TOP_NOTCH_DEPTH = 4.0
TOP_NOTCH_DEPTH_BELOW_TOP = 1.2
EDGE_RADIUS = 0.35
MESH_RESOLUTION = 0.12

rail_x = FRAME_WIDTH / 2 - FRAME_WALL / 2
lower = s3d.at(s3d.box("lower rail", FRAME_WIDTH, FRAME_DEPTH, FRAME_WALL), z=FRAME_WALL / 2)
upper = s3d.at(s3d.box("upper rail", FRAME_WIDTH, FRAME_DEPTH, FRAME_WALL), z=FRAME_HEIGHT + FRAME_WALL / 2)
left = s3d.at(s3d.box("left rail", FRAME_WALL, FRAME_DEPTH, FRAME_HEIGHT), x=-rail_x, z=FRAME_HEIGHT / 2 + FRAME_WALL / 2)
right = s3d.at(s3d.box("right rail", FRAME_WALL, FRAME_DEPTH, FRAME_HEIGHT), x=rail_x, z=FRAME_HEIGHT / 2 + FRAME_WALL / 2)
for rail in (lower, upper, left, right):
    s3d.fillet(rail, EDGE_RADIUS)
post = s3d.at(s3d.cylinder("upright", POST_RADIUS * 2, POST_HEIGHT), z=POST_BASE_Z)
cap = s3d.at(s3d.sphere("cap", POST_RADIUS * 2), z=POST_BASE_Z + POST_HEIGHT)
cap = s3d.scale(cap, (1, 1, 0.62))
solid = s3d.merge(lower, upper, left, right, post, cap)
cutter = s3d.at(s3d.box("top notch", TOP_NOTCH_WIDTH, TOP_NOTCH_DEPTH, TOP_NOTCH_DEPTH_BELOW_TOP), z=POST_BASE_Z + POST_HEIGHT - TOP_NOTCH_DEPTH_BELOW_TOP / 2)
s3d.cut(solid, cutter)