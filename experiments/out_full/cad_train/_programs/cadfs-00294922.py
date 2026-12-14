import sand3d as s3d

HALF_WIDTH = 30.0
SQUARE_WIDTH = 2.0 * HALF_WIDTH
EXTRUSION_DEPTH = 500.0
EXTRUSION_OFFSET = 25.0
HOLE_DIAMETER = 6.6
SIDE_HOLE_OFFSET = 15.0
HOLE_COUNT_ALONG_LENGTH = 3
HOLE_SPACING = EXTRUSION_DEPTH / (HOLE_COUNT_ALONG_LENGTH + 1)

body = s3d.box("Square_Prism", SQUARE_WIDTH, SQUARE_WIDTH, EXTRUSION_DEPTH)
body = s3d.hole(body, HOLE_DIAMETER)
transverse_frames = s3d.grid(1, HOLE_COUNT_ALONG_LENGTH, 0, HOLE_SPACING, on=s3d.Frame((0, -SIDE_HOLE_OFFSET, 2 * HOLE_SPACING), normal=(1, 0, 0), up=(0, 0, 1)))
body = s3d.hole(body, HOLE_DIAMETER, on=transverse_frames)
transverse_frames = s3d.grid(1, HOLE_COUNT_ALONG_LENGTH, 0, HOLE_SPACING, on=s3d.Frame((0, SIDE_HOLE_OFFSET, 2 * HOLE_SPACING), normal=(1, 0, 0), up=(0, 0, 1)))
body = s3d.hole(body, HOLE_DIAMETER, on=transverse_frames)
