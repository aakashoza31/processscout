import sand3d as s3d

RADIUS = 40
BODY_HEIGHT = 80
BASE_OFFSET = 25
NOTCH_WIDTH = 6
NOTCH_DEPTH = 5
NOTCH_HEIGHT = 5

body = s3d.at(s3d.cylinder("Body", RADIUS * 2, BODY_HEIGHT), z=BASE_OFFSET)
notch = s3d.at(s3d.box("Rim notch", NOTCH_WIDTH, NOTCH_DEPTH, NOTCH_HEIGHT), y=-RADIUS, z=BASE_OFFSET + BODY_HEIGHT - NOTCH_HEIGHT)
s3d.cut(body, notch)