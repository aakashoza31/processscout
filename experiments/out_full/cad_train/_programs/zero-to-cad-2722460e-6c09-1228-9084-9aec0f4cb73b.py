import sand3d as s3d

VERTICAL_HEIGHT = 80.0
HORIZONTAL_LENGTH = 80.0
LEG_THICKNESS = 10.0
BOSS_RADIUS = 6.0
BOSS_HEIGHT = 20.0
HOLE_DIAMETER = 5.0
CHAMFER_DIST = 2.0

foot = s3d.cylinder("Revolved bracket", 2 * HORIZONTAL_LENGTH, LEG_THICKNESS)
post = s3d.at(s3d.cylinder("Upright", 2 * LEG_THICKNESS, VERTICAL_HEIGHT - LEG_THICKNESS - CHAMFER_DIST), z=LEG_THICKNESS)
rim = s3d.at(s3d.cone("Upright rim", 2 * LEG_THICKNESS, CHAMFER_DIST, d2=2 * (LEG_THICKNESS - CHAMFER_DIST)), z=VERTICAL_HEIGHT - CHAMFER_DIST)
s3d.join(foot, post, rim)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), x=LEG_THICKNESS - BOSS_RADIUS, z=VERTICAL_HEIGHT / 2, rx=90)
s3d.join(foot, boss)
hole_depth = LEG_THICKNESS - CHAMFER_DIST * 0.5
spacing = (HORIZONTAL_LENGTH - LEG_THICKNESS) / 4.0
s3d.hole(foot, HOLE_DIAMETER, depth=hole_depth, on=[(LEG_THICKNESS + spacing, 0), (LEG_THICKNESS + 2 * spacing, 0), (LEG_THICKNESS + 3 * spacing, 0)])