import sand3d as s3d

BAR_LENGTH = 1371.6
BAR_WIDTH = 25.4
HOLE_DIAMETER = 13.49
HOLE_FROM_END = 101.6

bar = s3d.box("bar", BAR_LENGTH, BAR_WIDTH, BAR_WIDTH)
s3d.hole(bar, HOLE_DIAMETER, on=s3d.Frame((-BAR_LENGTH / 2 + HOLE_FROM_END, 0, BAR_WIDTH / 2), normal=(1, 0, 0)))