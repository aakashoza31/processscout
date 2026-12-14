import sand3d as s3d

WIDTH = 12.0
LENGTH = 24.0
DEPTH = 7.0
NOTCH_RADIUS = 4.75
NOTCH_OFFSET = 9.0

plate = s3d.extrude("Plate", s3d.rect(WIDTH, LENGTH), DEPTH)
notches = s3d.at(s3d.cylinder("notch", NOTCH_RADIUS * 2, DEPTH), on=[s3d.Frame((0, -NOTCH_OFFSET, 0)), s3d.Frame((0, NOTCH_OFFSET, 0))])
s3d.cut(plate, notches)