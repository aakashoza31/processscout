import sand3d as s3d

OUTER_RADIUS = 40.0
WALL_THICKNESS = 2.0
CHANNEL_LENGTH = 80.0
KEYWAY_WIDTH = 6.0
KEYWAY_DEPTH = 2.0
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 4.0
HOLE_ROWS = 3
HOLE_COLS = 5
HOLE_PITCH_Z = 20.0
HOLE_PITCH_THETA = 360.0 / 5

result = s3d.cylinder("result", OUTER_RADIUS * 2, CHANNEL_LENGTH)
cavity = s3d.at(s3d.cylinder("cavity", (OUTER_RADIUS - WALL_THICKNESS) * 2, CHANNEL_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(result, cavity)
keyway = s3d.at(s3d.box("keyway", KEYWAY_WIDTH, KEYWAY_DEPTH, CHANNEL_LENGTH), x=OUTER_RADIUS - KEYWAY_DEPTH / 2, y=-KEYWAY_DEPTH / 2, z=-CHANNEL_LENGTH / 2)
s3d.chamfer(keyway, CHAMFER_DISTANCE)
s3d.cut(result, keyway)
for row in range(HOLE_ROWS):
    frame = s3d.Frame((HOLE_PITCH_Z * (row + 1), 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    frames = s3d.ring(HOLE_COLS, OUTER_RADIUS - WALL_THICKNESS / 2, on=frame)
    s3d.hole(result, HOLE_DIAMETER * 2, depth=WALL_THICKNESS * 2 + 0.1, on=frames)
