import sand3d as s3d
BASE_HALF_WIDTH = 20.0
TOP_HALF_WIDTH = 14.5
BODY_HEIGHT = 13.0
CORNER_RADIUS = 3.0
HOLE_SPACING_FROM_CENTER = 10.0
HOLE_DIAMETER = 1.8
HOLE_HEIGHT = 2.0
body = s3d.loft("tapered_body", s3d.at(s3d.rect(BASE_HALF_WIDTH * 2, BASE_HALF_WIDTH * 2, r=CORNER_RADIUS)), s3d.at(s3d.rect(TOP_HALF_WIDTH * 2, TOP_HALF_WIDTH * 2, r=CORNER_RADIUS), z=BODY_HEIGHT))
hole_frames = s3d.grid(2, 1, HOLE_SPACING_FROM_CENTER * 2, on=s3d.Frame((0, BASE_HALF_WIDTH, HOLE_HEIGHT), normal=(0, 1, 0)))
s3d.hole(body, HOLE_DIAMETER, depth=BASE_HALF_WIDTH * 2, on=hole_frames)