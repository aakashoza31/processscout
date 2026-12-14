import sand3d as s3d

OUTER_LENGTH = 100.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 2.0
FILLET_RADIUS = 3.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 12.0
HOLE_SPACING = 20.0

body = s3d.extrude("channel", s3d.rect(OUTER_LENGTH, OUTER_WIDTH, r=FILLET_RADIUS), OUTER_HEIGHT)
channel = s3d.extrude("channel cutter", s3d.rect(OUTER_LENGTH - 2 * WALL_THICKNESS, OUTER_WIDTH - WALL_THICKNESS, r=FILLET_RADIUS), OUTER_HEIGHT - WALL_THICKNESS)
s3d.at(channel, z=WALL_THICKNESS)
s3d.cut(body, channel)
hole_frames = [s3d.Frame((x, OUTER_WIDTH / 2, OUTER_HEIGHT - WALL_THICKNESS - HOLE_DEPTH / 2), normal=(0, 1, 0), up=(0, 0, 1)) for x in (-46, -26, -6, 14, 34)]
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=hole_frames)