import sand3d as s3d

WIDTH = 12.7
HEIGHT = 12.7
CORNER_RADIUS = 2.38
LENGTH = 228.6
HOLE_RADIUS = 2.58
HOLE_DEPTH = WIDTH + 4.0
NOTCH_LENGTH = 12.7
NOTCH_HEIGHT = 6.35

beam = s3d.extrude("beam", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), LENGTH)
s3d.hole(beam, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=[s3d.Frame((0, 0, 6.35), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((0, 0, LENGTH - 6.35), normal=(1, 0, 0), up=(0, 0, 1))])
notch = s3d.box("notch", WIDTH + 4.0, NOTCH_HEIGHT, NOTCH_LENGTH)
notches = s3d.at(notch, y=HEIGHT / 4, z=0)
notch_end = s3d.at(s3d.copy(notch), y=HEIGHT / 4, z=LENGTH - NOTCH_LENGTH)
s3d.cut(beam, notches, notch_end)