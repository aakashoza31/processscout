import sand3d as s3d

OUTER_RADIUS = 40.0
WALL_THICKNESS = 2.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
CHANNEL_LENGTH = 80.0
HOLE_DIAMETER = 4.0
NUM_HOLES = 5
EDGE_MARGIN = 10.0
CHAMFER_SIZE = 0.2
USABLE_LENGTH = CHANNEL_LENGTH - 2 * EDGE_MARGIN
HOLE_SPACING = USABLE_LENGTH / (NUM_HOLES - 1)

profile = s3d.poly([
    s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=0, end=180),
    (-INNER_RADIUS, 0),
    s3d.arc(center=(0, 0), r=INNER_RADIUS, start=180, end=0),
    (OUTER_RADIUS, 0),
], chamfer=CHAMFER_SIZE)
body = s3d.extrude("Half-annular channel", profile, CHANNEL_LENGTH)
hole_frames = s3d.grid(1, NUM_HOLES, 0, HOLE_SPACING, on=s3d.Frame((INNER_RADIUS + WALL_THICKNESS / 2, 0, EDGE_MARGIN), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.hole(body, HOLE_DIAMETER, on=hole_frames)