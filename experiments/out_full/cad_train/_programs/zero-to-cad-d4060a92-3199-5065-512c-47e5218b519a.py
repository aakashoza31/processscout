import sand3d as s3d
LENGTH = 80
CHANNEL_WIDTH = 40
CHANNEL_HEIGHT = 30
WALL_THICKNESS = 4
WEB_SPLIT_GAP = 12
RIB_HEIGHT = 8
RIB_THICKNESS = 4
CHAMFER_SIZE = 2

outer = s3d.box("channel", LENGTH, CHANNEL_WIDTH, CHANNEL_HEIGHT)
inner = s3d.at(s3d.box("hollow", LENGTH - 2 * WALL_THICKNESS, CHANNEL_WIDTH - 2 * WALL_THICKNESS, CHANNEL_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, inner)
gap = s3d.box("web_split", LENGTH, WEB_SPLIT_GAP, 2 * WALL_THICKNESS)
s3d.cut(outer, gap)
rib_profile = s3d.poly([(0, 0), (0, RIB_THICKNESS), (RIB_HEIGHT, 0)])
rib_left = s3d.at(s3d.extrude("left_rib", rib_profile, LENGTH), x=-LENGTH / 2, y=-CHANNEL_WIDTH / 2 + WALL_THICKNESS, z=WALL_THICKNESS + RIB_HEIGHT, ry=90)
rib_right = s3d.at(s3d.extrude("right_rib", rib_profile, LENGTH), x=-LENGTH / 2, y=CHANNEL_WIDTH / 2 - WALL_THICKNESS, z=WALL_THICKNESS + RIB_HEIGHT, ry=90)
s3d.join(outer, rib_left, rib_right)