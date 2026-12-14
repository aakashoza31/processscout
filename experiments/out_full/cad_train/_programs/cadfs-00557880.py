import sand3d as s3d

LENGTH = 38.1
BASE_WIDTH = 4.7625
BAR_DEPTH = 7.9375
TOP_HOLE_RADIUS = 2.3
SIDE_HOLE_RADIUS = 2.38

bar = s3d.box("Bar", LENGTH, BASE_WIDTH, BAR_DEPTH)
s3d.hole(bar, 2 * TOP_HOLE_RADIUS, on=[(x - LENGTH / 2, 0) for x in (4.7625, 19.05, 33.3375)])
side_frames = [s3d.Frame((x - LENGTH / 2, 0, BAR_DEPTH / 2), normal=(0, 1, 0), up=(0, 0, 1)) for x in (9.525, 28.575)]
s3d.hole(bar, 2 * SIDE_HOLE_RADIUS, on=side_frames)
