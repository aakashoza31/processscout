import sand3d as s3d
OUTER_HALF_WIDTH = 23.32
OUTER_HALF_LENGTH = 41.74
INNER_HALF_WIDTH = 20.98
INNER_HALF_LENGTH = 39.18
HEIGHT = 25.4
NOTCH_HALF_WIDTH = 12.58
NOTCH_BOTTOM = 17.75
NOTCH_TOP = 33.05
HOLE_RADIUS = 4.43
HOLE_CENTER_HEIGHT = 12.7
frame = s3d.extrude("Rectangular shell", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_LENGTH), HEIGHT)
opening = s3d.extrude("Interior opening", s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_LENGTH), HEIGHT + 2, on=s3d.Frame((0, 0, -1)))
s3d.cut(frame, opening)
notches = s3d.box("Side wall notches", 2 * OUTER_HALF_WIDTH + 2, 2 * NOTCH_HALF_WIDTH, NOTCH_TOP - NOTCH_BOTTOM + 2)
notches = s3d.at(notches, z=NOTCH_BOTTOM - 1)
s3d.cut(frame, notches)
s3d.hole(frame, 2 * HOLE_RADIUS, on=[s3d.Frame((0, -OUTER_HALF_LENGTH, HOLE_CENTER_HEIGHT), normal=(0, -1, 0)), s3d.Frame((0, OUTER_HALF_LENGTH, HOLE_CENTER_HEIGHT), normal=(0, 1, 0))])