import sand3d as s3d

BODY_RADIUS = 4.25
BODY_DEPTH = 20
EDGE_FILLET_RADIUS = 0.5
POST_RADIUS = 0.5
POST_DEPTH = 5

body = s3d.cylinder("Body", BODY_RADIUS * 2, BODY_DEPTH)
s3d.fillet(body, EDGE_FILLET_RADIUS, edges="all")
post = s3d.at(s3d.cylinder("Post", POST_RADIUS * 2, POST_DEPTH), z=BODY_DEPTH)
s3d.join(body, post)