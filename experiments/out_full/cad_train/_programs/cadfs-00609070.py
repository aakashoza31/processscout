import sand3d as s3d
OUTER_RADIUS = 4.2
FRONT_RADIUS = 4.15
POCKET_RADIUS = 1.6
BODY_DEPTH = 17.4
POCKET_DEPTH = 5.0
body = s3d.cylinder("MainBody", OUTER_RADIUS * 2, BODY_DEPTH)
s3d.hole(body, POCKET_RADIUS * 2, depth=4.0, on=s3d.Frame((0, -OUTER_RADIUS, BODY_DEPTH / 2), normal=(0, -1, 0)))