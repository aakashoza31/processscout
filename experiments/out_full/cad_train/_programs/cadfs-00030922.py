import sand3d as s3d

PLATE_THICKNESS = 2.0
HEX_X = 26.865
HEX_Y = 15.51
HEX_TIP_Y = 31.02
POST_RADIUS = 2.5
POST_HEIGHT = 45.0
TOP_EDGE_RADIUS = 2.0

base = s3d.extrude("hexagonal plate", s3d.poly([(HEX_X, HEX_Y), (HEX_X, -HEX_Y), (0, -HEX_TIP_Y), (-HEX_X, -HEX_Y), (-HEX_X, HEX_Y), (0, HEX_TIP_Y)]), PLATE_THICKNESS)
post = s3d.cylinder("post", POST_RADIUS * 2, POST_HEIGHT)
s3d.fillet(post, TOP_EDGE_RADIUS, edges="top")
posts = s3d.at(post, on=[s3d.Frame((-14.55, 0, PLATE_THICKNESS)), s3d.Frame((6.8325, -11.83, PLATE_THICKNESS)), s3d.Frame((6.39, 12.6, PLATE_THICKNESS))])
s3d.join(base, posts)