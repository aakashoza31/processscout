import sand3d as s3d

OUTER_SQUARE_SIZE = 60.0
WALL_THICKNESS = 2.0
NOTCH_WIDTH = 12.0
NOTCH_DEPTH = 6.0
PIPE_LENGTH = 80.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 3.0
HOLES_PER_FACE = 4
HOLE_SPACING = PIPE_LENGTH / (HOLES_PER_FACE + 1)

OUTER_HALF = OUTER_SQUARE_SIZE / 2
INNER_HALF = OUTER_HALF - WALL_THICKNESS
INNER_NOTCH_X = OUTER_HALF - NOTCH_WIDTH - WALL_THICKNESS
INNER_NOTCH_DEPTH = NOTCH_DEPTH - WALL_THICKNESS

outer_profile = s3d.poly([
    (0, 0),
    (-OUTER_HALF, -OUTER_HALF),
    (OUTER_HALF, -OUTER_HALF),
    (OUTER_HALF, OUTER_HALF),
    (OUTER_HALF - NOTCH_WIDTH, OUTER_HALF),
    (OUTER_HALF - NOTCH_WIDTH, OUTER_HALF - NOTCH_DEPTH),
    (-OUTER_HALF, OUTER_HALF - NOTCH_DEPTH),
])
inner_profile = s3d.poly([
    (0, 0),
    (-INNER_HALF, -INNER_HALF),
    (INNER_HALF, -INNER_HALF),
    (INNER_HALF, INNER_HALF),
    (INNER_NOTCH_X, INNER_HALF),
    (INNER_NOTCH_X, INNER_HALF - INNER_NOTCH_DEPTH),
    (-INNER_HALF, INNER_HALF - NOTCH_DEPTH),
])

shell = s3d.extrude("shell", outer_profile, PIPE_LENGTH)
cavity = s3d.at(s3d.extrude("cavity", inner_profile, PIPE_LENGTH), z=WALL_THICKNESS)
s3d.cut(shell, cavity)
s3d.chamfer(shell, CHAMFER_SIZE, angle=45)

plus_frames = [s3d.Frame((OUTER_HALF, 0, i * HOLE_SPACING), normal=(1, 0, 0)) for i in range(HOLES_PER_FACE)]
minus_frames = [s3d.Frame((-OUTER_HALF, 0, HOLE_SPACING / 2 + i * HOLE_SPACING), normal=(-1, 0, 0)) for i in range(HOLES_PER_FACE)]
for frames in (plus_frames, minus_frames):
    s3d.hole(shell, HOLE_DIAMETER, depth=WALL_THICKNESS + 2 * WALL_THICKNESS, on=frames)
