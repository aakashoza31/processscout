import sand3d as s3d
BAR_WIDTH = 19.05
BAR_HEIGHT = 19.05
BAR_LENGTH = 508
HOLE_RADIUS = 1.5875
HOLE_DEPTH = 25.4
HOLE_OFFSET = 76.2
bar = s3d.box("Bar", BAR_WIDTH, BAR_HEIGHT, BAR_LENGTH)
s3d.hole(bar, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=[s3d.Frame((BAR_WIDTH / 2, 0, HOLE_OFFSET), normal=(1, 0, 0)), s3d.Frame((BAR_WIDTH / 2, 0, BAR_LENGTH / 2), normal=(1, 0, 0)), s3d.Frame((BAR_WIDTH / 2, 0, BAR_LENGTH - HOLE_OFFSET), normal=(1, 0, 0))])