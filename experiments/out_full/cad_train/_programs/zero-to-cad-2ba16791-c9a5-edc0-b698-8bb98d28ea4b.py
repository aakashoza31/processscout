import sand3d as s3d

OUTER_DIAMETER = 80
WALL_THICKNESS = 5
HOUSING_LENGTH = 40
KEYWAY_WIDTH = 8
KEYWAY_DEPTH = WALL_THICKNESS - 1
CHAMFER_SIZE = 2
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_SPACING = 30
BOSS_CLEARANCE = 2
BOSS_HEIGHT = 10
BOSS_OFFSET = 5

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
boss_radius = outer_radius - WALL_THICKNESS - BOSS_CLEARANCE

base = s3d.cylinder("Housing", OUTER_DIAMETER, HOUSING_LENGTH)
s3d.chamfer(base, CHAMFER_SIZE, edges=("top", "bottom"))
cavity = s3d.at(s3d.cylinder("Cavity", inner_radius * 2, HOUSING_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(base, cavity)
keyway = s3d.at(s3d.box("Keyway cutter", WALL_THICKNESS + KEYWAY_DEPTH, KEYWAY_WIDTH, HOUSING_LENGTH), x=outer_radius - KEYWAY_DEPTH / 2 + (WALL_THICKNESS + KEYWAY_DEPTH) / 2, z=-HOUSING_LENGTH / 2)
s3d.cut(base, keyway)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=[s3d.Frame((-MOUNT_HOLE_SPACING / 2, HOUSING_LENGTH / 2, 0)), s3d.Frame((MOUNT_HOLE_SPACING / 2, HOUSING_LENGTH / 2, 0))])
boss = s3d.at(s3d.cylinder("Boss", boss_radius * 2, BOSS_HEIGHT), z=BOSS_OFFSET)
s3d.join(base, boss)