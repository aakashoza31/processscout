import sand3d as s3d

BODY_RADIUS = 12.5
BODY_DEPTH = 5.0
TOP_LIP_DEPTH = 0.4
POCKET_RADIUS = 6.25
POCKET_DEPTH = 2.0
POCKET_Y = -0.481
POST_X = -8.0
POST_Y = 0.0
POST_RADIUS = 2.0
POST_HEIGHT = 3.0
BODY_EDGE_ROUND = 2.0
POST_EDGE_ROUND = 1.0

body = s3d.cylinder("Body", BODY_RADIUS * 2, BODY_DEPTH)
s3d.fillet(body, BODY_EDGE_ROUND, edges="top")
lip = s3d.at(s3d.cylinder("Top layer", BODY_RADIUS * 2, TOP_LIP_DEPTH), z=BODY_DEPTH)
s3d.join(body, lip)
s3d.pocket(body, s3d.circle(POCKET_RADIUS * 2), depth=POCKET_DEPTH, on=body.face("bottom").move(y=POCKET_Y))
post = s3d.at(s3d.cylinder("Post", POST_RADIUS * 2, POST_HEIGHT), x=POST_X, y=POST_Y, z=BODY_DEPTH + TOP_LIP_DEPTH)
s3d.fillet(post, POST_EDGE_ROUND, edges="top")
