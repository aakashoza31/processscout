import sand3d as s3d

BODY_WIDTH = 250.0
BODY_HEIGHT = 200.0
BODY_DEPTH = 150.0
OPENING_WIDTH = 75.0
OPENING_HEIGHT = 125.0
OPENING_DEPTH = 50.0
HOLE_RADIUS = 30.0

body = s3d.box("Body", BODY_WIDTH, BODY_HEIGHT, BODY_DEPTH)
recess = s3d.at(s3d.box("Rectangular_Recess", OPENING_DEPTH, OPENING_WIDTH, OPENING_HEIGHT), x=-BODY_WIDTH / 2 + OPENING_DEPTH / 2, z=BODY_DEPTH / 2)
s3d.cut(body, recess)
passage = s3d.at(s3d.cylinder("Circular_Passage", HOLE_RADIUS * 2, BODY_WIDTH), ry=90, x=-BODY_WIDTH / 2, z=BODY_DEPTH / 2)
s3d.cut(body, passage)