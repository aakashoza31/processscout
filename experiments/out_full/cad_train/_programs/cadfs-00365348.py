import sand3d as s3d
SIDE_LENGTH = 76.2
BASE_HEIGHT = 25.4
NOTCH_WIDTH = 25.4
NOTCH_DEPTH = 32.766
NOTCH_HEIGHT = 9.053
body = s3d.box("body", SIDE_LENGTH, SIDE_LENGTH, BASE_HEIGHT)
s3d.pocket(body, s3d.rect(NOTCH_WIDTH, NOTCH_DEPTH), depth=NOTCH_HEIGHT, on=body.face("top").move(x=-NOTCH_WIDTH / 2, y=SIDE_LENGTH / 2 - NOTCH_DEPTH / 2))