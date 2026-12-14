import sand3d as s3d
OUTER_RADIUS = 19.05
INNER_RADIUS = 12.7
LOWER_HEIGHT = 25.4
DEPTH = 25.4
HOLE_RADIUS = 3.175
HOLE_SPACING_HALF = 12.7
BLIND_HOLE_DEPTH = 12.7
body = s3d.at(s3d.extrude("Body", s3d.poly([(-OUTER_RADIUS, -LOWER_HEIGHT), (OUTER_RADIUS, -LOWER_HEIGHT), (OUTER_RADIUS, 0), s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=0, end=180)]), DEPTH, both=True), rx=90, z=LOWER_HEIGHT)
s3d.hole(body, INNER_RADIUS * 2, on=s3d.Frame((0, 0, LOWER_HEIGHT), normal=(0, 1, 0)))
s3d.hole(body, HOLE_RADIUS * 2, depth=BLIND_HOLE_DEPTH, on=s3d.grid(2, 1, HOLE_SPACING_HALF * 2, on=s3d.Frame((0, 0, 0))))