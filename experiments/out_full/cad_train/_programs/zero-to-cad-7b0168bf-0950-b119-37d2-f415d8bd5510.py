import sand3d as s3d

CLIP_LENGTH = 80.0
BASE_WIDTH = 30.0
BASE_HEIGHT = 20.0
TAPER_FACTOR = 0.6
LOFT_STEPS = 6
HOLE_DIAMETER = 8.0
SEAT_WIDTH = 15.0
SEAT_HEIGHT = 10.0
SEAT_DEPTH = 5.0
CLEARANCE = CLIP_LENGTH / LOFT_STEPS / 10

bottom = s3d.rect(BASE_WIDTH, BASE_HEIGHT)
top = s3d.at(s3d.rect(BASE_WIDTH * TAPER_FACTOR, BASE_HEIGHT * TAPER_FACTOR), z=CLIP_LENGTH)
body = s3d.loft("Result", bottom, top)
s3d.hole(body, HOLE_DIAMETER)
s3d.pocket(body, s3d.rect(SEAT_WIDTH, SEAT_HEIGHT), depth=SEAT_DEPTH, on=body.face("end"))