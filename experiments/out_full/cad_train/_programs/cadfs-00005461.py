import sand3d as s3d

BAR_WIDTH = 8
BAR_LENGTH = 82
BAR_DEPTH = 8
BAR_Z_OFFSET = 25
HOLE_RADIUS = 2.2
HOLE_COUNT = 7
HOLE_SPACING = 12
FIRST_HOLE_OFFSET = 5
BOOLEAN_CLEARANCE = 4

bar = s3d.box("Perforated bar", BAR_WIDTH, BAR_LENGTH, BAR_DEPTH)
top_frames = s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(y=FIRST_HOLE_OFFSET - BAR_LENGTH / 2, z=BAR_DEPTH)
s3d.hole(bar, 2 * HOLE_RADIUS, depth=BAR_DEPTH + 2 * BOOLEAN_CLEARANCE, on=top_frames)
side_frames = [s3d.Frame((BAR_WIDTH / 2, FIRST_HOLE_OFFSET + i * HOLE_SPACING - BAR_LENGTH / 2, BAR_DEPTH / 2), normal=(1, 0, 0)) for i in range(HOLE_COUNT)]
s3d.hole(bar, 2 * HOLE_RADIUS, depth=BAR_WIDTH + 2 * BOOLEAN_CLEARANCE, on=side_frames)