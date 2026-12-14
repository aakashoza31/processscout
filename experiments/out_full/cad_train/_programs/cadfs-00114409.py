import sand3d as s3d
OUTER_WIDTH = 31.75
OUTER_DEPTH = 50.8
WALL = 1.5748
HALF_LENGTH = 101.6
TOTAL_LENGTH = 2.0 * HALF_LENGTH
INNER_WIDTH = OUTER_WIDTH - 2.0 * WALL
INNER_DEPTH = OUTER_DEPTH - 2.0 * WALL
NOTCH_WIDTH = 25.4
NOTCH_LENGTH = 25.4
LARGE_HOLE_RADIUS = 14.2875
SMALL_HOLE_RADIUS = 2.38
SMALL_HOLE_X = 9.33
SMALL_HOLE_Z = 85.53
part = s3d.box("Part", OUTER_WIDTH, OUTER_DEPTH, TOTAL_LENGTH)
cavity = s3d.box("Cavity", INNER_WIDTH, INNER_DEPTH, TOTAL_LENGTH + 2.0 * WALL)
s3d.cut(part, s3d.at(cavity, z=-WALL))
notch = s3d.box("EndNotch", 2.0 * WALL + 1.0, NOTCH_WIDTH, NOTCH_LENGTH)
notch_frames = [s3d.Frame((x, 0, z)) for x in (-OUTER_WIDTH / 2.0, OUTER_WIDTH / 2.0) for z in (NOTCH_LENGTH / 2.0, TOTAL_LENGTH - NOTCH_LENGTH / 2.0)]
s3d.cut(part, s3d.at(notch, on=notch_frames))
s3d.hole(part, 2.0 * LARGE_HOLE_RADIUS, on=s3d.Frame((0, 0, HALF_LENGTH), normal=(0, 1, 0)))
small_frames = [s3d.Frame((x, 0, z), normal=(0, 1, 0)) for x in (-SMALL_HOLE_X, SMALL_HOLE_X) for z in (HALF_LENGTH - SMALL_HOLE_Z, HALF_LENGTH + SMALL_HOLE_Z)]
s3d.hole(part, 2.0 * SMALL_HOLE_RADIUS, on=small_frames)