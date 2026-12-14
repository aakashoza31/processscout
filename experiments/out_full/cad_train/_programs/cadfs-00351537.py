import sand3d as s3d

BAR_LENGTH = 2.0 * 41.275
BAR_WIDTH = 2.0 * 4.7625
BAR_HEIGHT = 9.525
TOP_HOLE_OFFSET = 34.925
TOP_HOLE_RADIUS = 1.79
SIDE_HOLE_OFFSET = 22.225
SIDE_HOLE_RADIUS = 2.38
THROUGH_DEPTH = 25.4

bar = s3d.box("Bar", BAR_LENGTH, BAR_WIDTH, BAR_HEIGHT)
s3d.hole(bar, 2.0 * TOP_HOLE_RADIUS, depth=THROUGH_DEPTH, on=s3d.grid(2, 1, 2.0 * TOP_HOLE_OFFSET, 0))
side_frames = s3d.grid(2, 1, 2.0 * SIDE_HOLE_OFFSET, 0, on=s3d.Frame((0, 0, BAR_HEIGHT / 2), normal=(0, 1, 0)))
s3d.hole(bar, 2.0 * SIDE_HOLE_RADIUS, depth=THROUGH_DEPTH, on=side_frames)