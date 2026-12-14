import sand3d as s3d

OUTER_MAJOR = 30.0
OUTER_MINOR = 20.0
CHANNEL_LENGTH = 60.0
WALL_THICKNESS = 2.0
HOLE_DIAMETER = 3.0
HOLE_PATTERN_RADIUS = 12.0

shell = s3d.extrude("lofted_oval_shell", s3d.ellipse(2 * OUTER_MAJOR, 2 * OUTER_MINOR), CHANNEL_LENGTH)
cavity = s3d.at(s3d.extrude("shell_cavity", s3d.ellipse(2 * (OUTER_MAJOR - WALL_THICKNESS), 2 * (OUTER_MINOR - WALL_THICKNESS)), CHANNEL_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(shell, cavity)
s3d.hole(shell, HOLE_DIAMETER, depth=WALL_THICKNESS, on=s3d.ring(6, HOLE_PATTERN_RADIUS).move(z=CHANNEL_LENGTH - WALL_THICKNESS))