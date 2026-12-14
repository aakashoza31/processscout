import sand3d as s3d

DISC_OUTER_RADIUS = 45.0
DISC_THICKNESS = 10.0
WALL_THICKNESS = 2.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 8.0
CHAMFER_SIZE = 0.5
SHAFT_HOLE_DIAMETER = 8.0

# Hollow the disc without opening either face.
disc = s3d.cylinder("disc", 2 * DISC_OUTER_RADIUS, DISC_THICKNESS)
cavity = s3d.at(s3d.cylinder("cavity", 2 * (DISC_OUTER_RADIUS - WALL_THICKNESS), DISC_THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(disc, cavity)

boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=DISC_THICKNESS)
s3d.join(disc, boss)

bore = s3d.at(s3d.cylinder("shaft bore", SHAFT_HOLE_DIAMETER, BOSS_HEIGHT + 2 * WALL_THICKNESS), z=DISC_THICKNESS - WALL_THICKNESS)
s3d.cut(disc, bore)
s3d.chamfer(disc, CHAMFER_SIZE, edges="top", angle=30)