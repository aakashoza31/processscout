import sand3d as s3d

BAR_WIDTH = 10
BAR_HEIGHT = 10
BAR_LENGTH = 250
SMALL_RADIUS = 1.5
LARGE_RADIUS = 2
CUT_DEPTH = 25

bar = s3d.box("bar", BAR_WIDTH, BAR_HEIGHT, BAR_LENGTH)
s3d.hole(bar, 2 * SMALL_RADIUS, on=[(0, 0, -140.5), (0, 0, -235), (0, 0, -15), (0, 0, -109.5)])