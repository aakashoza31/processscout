import sand3d as s3d

SIDE = 40
HOLE_RADIUS = 15
LEFT_HOLE_HEIGHT = 19.73
BOTTOM_HOLE_HEIGHT = 19.66

block = s3d.box("Perforated block", SIDE, SIDE, SIDE)
s3d.hole(block, 2 * HOLE_RADIUS)
s3d.hole(block, 2 * HOLE_RADIUS, on=s3d.Frame((0, 0, LEFT_HOLE_HEIGHT), normal=(1, 0, 0)))
s3d.hole(block, 2 * HOLE_RADIUS, on=s3d.Frame((0, 0, BOTTOM_HOLE_HEIGHT), normal=(0, 1, 0)))