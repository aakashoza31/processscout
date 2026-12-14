import sand3d as s3d

WIDTH = 80
DEPTH = 50
HEIGHT = 20
NOTCH_WIDTH = 20
NOTCH_HEIGHT = 10
NOTCH_DEPTH = 5

body = s3d.box("Body", WIDTH, DEPTH, HEIGHT)
notch_plane = s3d.Frame((0, DEPTH / 2, 0), normal=(0, 1, 0), up=(0, 0, 1))
s3d.pocket(body, s3d.rect(NOTCH_WIDTH, NOTCH_HEIGHT), depth=NOTCH_DEPTH, on=notch_plane)