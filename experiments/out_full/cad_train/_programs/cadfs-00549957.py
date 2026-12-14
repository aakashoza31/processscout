import sand3d as s3d
OUTER_RADIUS = 21.0
RIM_INNER_RADIUS = 19.0
BODY_HEIGHT = 14.0
RIM_HEIGHT = 2.5
RIM_WIDTH = OUTER_RADIUS - RIM_INNER_RADIUS
POCKET_HALF_X = 7.5
POCKET_HALF_Y = 6.5
POCKET_CORNER_RADIUS = 1.5
POCKET_DEPTH = 5.0
POCKET_BOTTOM = BODY_HEIGHT - POCKET_DEPTH
CHAMFER_WIDTH = 1.0
body = s3d.cylinder("Body", OUTER_RADIUS * 2, BODY_HEIGHT)
s3d.chamfer(body, CHAMFER_WIDTH, edges="top", angle=30)
pocket_profile = s3d.rect(POCKET_HALF_X * 2, POCKET_HALF_Y * 2, r=POCKET_CORNER_RADIUS)
s3d.pocket(body, pocket_profile, depth=POCKET_DEPTH, on=body.face("top"))
rim_outer = s3d.cylinder("Raised rim", OUTER_RADIUS * 2, RIM_HEIGHT)
rim_inner = s3d.cylinder("Rim opening tool", RIM_INNER_RADIUS * 2, RIM_HEIGHT)
s3d.cut(rim_outer, rim_inner)
s3d.at(rim_outer, z=BODY_HEIGHT)
s3d.join(body, rim_outer)