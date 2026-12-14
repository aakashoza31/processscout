import sand3d as s3d

BAR_WIDTH = 150.0
BAR_LENGTH = 2000.0
BAR_THICKNESS = 75.0
POCKET_HALF_WIDTH = 36.88
POCKET_WIDTH = 2.0 * POCKET_HALF_WIDTH
POCKET_LENGTH = 145.1 - 77.16
POCKET_CENTER_Y = -(77.16 + 145.1) / 2.0
LARGE_HOLE_RADIUS = 25.0
SMALL_HOLE_RADIUS = 5.0
HOLE_SPACING = 300.0
HOLE_X_OFFSET = 41.88
HOLE_Y_OFFSET = 41.88
FIRST_HOLE_Y = -342.76
CUT_DEPTH = 25.0

part = s3d.box("Part", BAR_WIDTH, BAR_LENGTH, BAR_THICKNESS)
s3d.pocket(part, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=CUT_DEPTH, on=s3d.Frame((0, POCKET_CENTER_Y, BAR_THICKNESS)))
groups = s3d.grid(1, 4, 0, HOLE_SPACING).move(y=FIRST_HOLE_Y)
s3d.hole(part, 2.0 * LARGE_HOLE_RADIUS, depth=CUT_DEPTH, on=groups)
small_holes = []
for frame in groups:
    small_holes.extend(s3d.grid(2, 2, 2.0 * HOLE_X_OFFSET, 2.0 * HOLE_Y_OFFSET, on=frame))
s3d.hole(part, 2.0 * SMALL_HOLE_RADIUS, depth=CUT_DEPTH, on=small_holes)
