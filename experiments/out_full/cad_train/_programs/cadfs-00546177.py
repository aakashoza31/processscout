import sand3d as s3d

LENGTH = 148.0
WIDTH = 36.0
HEIGHT = 39.0
CHANNEL_WIDTH = 12.0
CHANNEL_BOTTOM = 10.0
CHANNEL_TOP = HEIGHT - 10.0
NOTCH_LENGTH = 15.0
NOTCH_DEPTH = 4.0
NOTCH_CENTER_X = -56.5
HOLE_RADIUS = 4.5
HOLE_X = 64.0
HOLE_Y = 0.0

body = s3d.box("ParametricBody", LENGTH, WIDTH, HEIGHT)
s3d.pocket(body, s3d.rect(LENGTH + 2.0, CHANNEL_WIDTH), depth=CHANNEL_TOP - CHANNEL_BOTTOM, on=body.face("top").move(z=-(HEIGHT - CHANNEL_TOP)))
s3d.pocket(body, s3d.rect(NOTCH_LENGTH, WIDTH + 2.0), depth=NOTCH_DEPTH, on=body.face("top").move(x=NOTCH_CENTER_X))
s3d.hole(body, HOLE_RADIUS * 2.0, on=(HOLE_X, HOLE_Y))