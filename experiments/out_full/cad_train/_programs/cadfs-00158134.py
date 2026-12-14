import sand3d as s3d

X_MIN = -49.57
X_MAX = 47.81
Z_MIN = -32.7
Z_MAX = 47.95
SWEEP_LENGTH = 55.43
WALL_THICKNESS = 2.5
HOLE_DIAMETER = 30.0
HOLE_DEPTH = 12.0

width = X_MAX - X_MIN
height = Z_MAX - Z_MIN
body = s3d.box("ShelledSweep", SWEEP_LENGTH, width, height)
cavity = s3d.box("cavity", SWEEP_LENGTH - WALL_THICKNESS + WALL_THICKNESS * 0.02, width - 2 * WALL_THICKNESS, height - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, x=-WALL_THICKNESS / 2, z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH + HOLE_DEPTH * 0.02, on=s3d.Frame((0, 0, height)))