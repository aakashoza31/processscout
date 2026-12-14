import sand3d as s3d
import math

WIDTH = 101.6
THICKNESS = 50.8
LENGTH = 355.6
NOTCH_DEPTH = 50.8
SMALL_RADIUS = 3.175
LARGE_RADIUS = 6.35
COUNTERSINK_DEPTH = 6.35

part = s3d.box("Part", WIDTH, THICKNESS, LENGTH)
notch = s3d.box("notch", WIDTH, THICKNESS / 2, NOTCH_DEPTH)
s3d.at(notch, y=THICKNESS / 4)
s3d.cut(part, notch)
s3d.hole(part, 2 * SMALL_RADIUS, depth=THICKNESS / 2, on=s3d.Frame((0, 0, LENGTH), normal=(0, 0, 1)))
s3d.hole(part, 2 * SMALL_RADIUS, on=s3d.Frame((0, -THICKNESS / 2, LENGTH - 25.4), normal=(0, -1, 0)))
s3d.hole(part, 2 * SMALL_RADIUS, csk=(2 * LARGE_RADIUS, 60), on=s3d.Frame((0, -THICKNESS / 2, 25.4), normal=(0, -1, 0)))