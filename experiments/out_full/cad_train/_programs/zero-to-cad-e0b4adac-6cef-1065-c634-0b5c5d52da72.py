import sand3d as s3d

OUTER_DIAMETER = 70.0
CAP_HEIGHT = 40.0
WALL_THICKNESS = 4.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 2.0
RIB_SPACING = 8.0
CHAMFER_SIZE = 1.0
POST_RADIUS = 1.5
POST_HEIGHT = 3.0

INNER_DIAMETER = OUTER_DIAMETER - 2 * WALL_THICKNESS
OUTER_RADIUS = OUTER_DIAMETER / 2
INNER_RADIUS = INNER_DIAMETER / 2
PLATFORM_HEIGHT = CAP_HEIGHT - WALL_THICKNESS
BOSS_RADIUS = INNER_RADIUS * 0.5
RIB_DEPTH = OUTER_RADIUS * 0.6
RIB_HEIGHT_BOX = CAP_HEIGHT * 0.5
POST_HEIGHT_BODY = POST_HEIGHT - CHAMFER_SIZE
POST_TOP_RADIUS = POST_RADIUS - CHAMFER_SIZE

cap = s3d.cylinder("cap", OUTER_DIAMETER, CAP_HEIGHT)
s3d.join(cap, s3d.cylinder("platform", INNER_DIAMETER, PLATFORM_HEIGHT))
s3d.join(cap, s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, WALL_THICKNESS), z=PLATFORM_HEIGHT))
rib = s3d.at(s3d.tube("concentric rib", INNER_DIAMETER + 2 * RIB_WIDTH, INNER_DIAMETER, RIB_HEIGHT), z=PLATFORM_HEIGHT)
s3d.join(cap, rib)
side_ribs = s3d.at(s3d.box("side rib", WALL_THICKNESS, RIB_DEPTH, RIB_HEIGHT_BOX), on=s3d.ring(4, OUTER_RADIUS - WALL_THICKNESS / 2))
s3d.join(cap, side_ribs)

post = s3d.cylinder("post", POST_RADIUS * 2, POST_HEIGHT_BODY)
post_top = s3d.at(s3d.cone("post top", POST_RADIUS * 2, CHAMFER_SIZE, d2=POST_TOP_RADIUS * 2), z=POST_HEIGHT_BODY)
post_unit = s3d.join(post, post_top)
post_frames = s3d.grid(2, 2, INNER_RADIUS, INNER_RADIUS).move(z=PLATFORM_HEIGHT + RIB_HEIGHT + POST_HEIGHT / 2)
posts = s3d.at(s3d.copy(post_unit), on=post_frames)
s3d.delete(post_unit)
s3d.join(cap, posts)