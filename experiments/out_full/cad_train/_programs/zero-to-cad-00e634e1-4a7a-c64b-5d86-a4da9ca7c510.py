import sand3d as s3d

OUTER_DIAMETER = 80.0
COVER_HEIGHT = 12.0
SHELL_THICKNESS = 2.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 2.0
CHAMFER_SIZE = 1.0
REINFORCEMENT_RADIUS = 6.0
HOLE_DIAMETER = 6.0
HOLE_PATTERN_RADIUS = 30.0
HOLE_PATTERN_COUNT = 4

cover = s3d.cylinder("Cover", OUTER_DIAMETER, COVER_HEIGHT)
s3d.chamfer(cover, CHAMFER_SIZE, edges="top bottom", angle=45)
cavity = s3d.at(s3d.cylinder("Internal cavity", OUTER_DIAMETER - 2 * SHELL_THICKNESS, COVER_HEIGHT - 2 * SHELL_THICKNESS), z=SHELL_THICKNESS)
s3d.cut(cover, cavity)
reinforcement = s3d.cylinder("Central reinforcement", 2 * REINFORCEMENT_RADIUS, COVER_HEIGHT)
s3d.join(cover, reinforcement)
groove = s3d.at(s3d.tube("Annular groove cutter", OUTER_DIAMETER - 2 * SHELL_THICKNESS + GROOVE_WIDTH, OUTER_DIAMETER - 2 * SHELL_THICKNESS - GROOVE_WIDTH, GROOVE_DEPTH), z=COVER_HEIGHT - GROOVE_DEPTH)
s3d.cut(cover, groove)
s3d.hole(cover, HOLE_DIAMETER, on=s3d.ring(HOLE_PATTERN_COUNT, HOLE_PATTERN_RADIUS))