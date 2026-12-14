import sand3d as s3d

BODY_LENGTH = 40.0
BODY_HEIGHT = 16.5
BODY_DEPTH = 20.0
INNER_HEIGHT = 10.5
RECESS_DEPTH = 5.0
HOLE_RADIUS = 1.25
HOLE_SPACING = 10.0
HOLE_COUNT = 3

body = s3d.box("Body", BODY_LENGTH, BODY_HEIGHT, BODY_DEPTH)
recess_height = BODY_HEIGHT / 2 - INNER_HEIGHT / 2
recess_y = -BODY_HEIGHT / 2 + recess_height / 2
recess = s3d.at(s3d.box("Underside recess", BODY_LENGTH, recess_height, RECESS_DEPTH), y=recess_y)
s3d.cut(body, recess)
hole_frames = s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(z=BODY_DEPTH / 2).turn(rx=90)
s3d.hole(body, HOLE_RADIUS * 2, on=hole_frames)