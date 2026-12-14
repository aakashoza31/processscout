import sand3d as s3d

BASE_LENGTH = 127.0
BASE_WIDTH = 50.8
BASE_DEPTH = 6.35
POST_WIDTH = 9.525
POST_DEPTH = 9.525
POST_HEIGHT = 25.4
PIN_DIAMETER = 9.525
PIN_HEIGHT = 25.4

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_DEPTH)
post = s3d.at(s3d.extrude("RectangularPost", s3d.rect(POST_WIDTH, POST_DEPTH), POST_HEIGHT), x=33.3375, y=-1.5875)
pin = s3d.at(s3d.cylinder("CircularPost", PIN_DIAMETER, PIN_HEIGHT), x=-33.3375, y=-1.5875)
s3d.join(base, post, pin)