import sand3d as s3d
DISC_DIAMETER = 80.0
DISC_THICKNESS = 8.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 12.0
BOSS_FILLET = 2.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 2.0
BLADE_LENGTH = 30.0
BLADE_THICKNESS = 8.0
BLADE_WIDTH = 4.0
BLADE_ROOT_RADIUS = BOSS_DIAMETER / 2 + 2.0
NUM_BLADES = 4
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 40.0
base = s3d.cylinder("Parametric part", DISC_DIAMETER, DISC_THICKNESS)
groove = s3d.at(s3d.tube("Groove", DISC_DIAMETER, DISC_DIAMETER - 2 * GROOVE_WIDTH, GROOVE_DEPTH), z=DISC_THICKNESS - GROOVE_DEPTH)
s3d.cut(base, groove)
boss = s3d.at(s3d.fillet(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), BOSS_FILLET, edges="top bottom"), z=DISC_THICKNESS)
s3d.join(base, boss)
blade = s3d.box("Blade", BLADE_LENGTH, BLADE_THICKNESS, BLADE_WIDTH)
blade_center_radius = BLADE_ROOT_RADIUS + BLADE_LENGTH / 2
blades = s3d.at(blade, on=s3d.ring(NUM_BLADES, blade_center_radius), z=DISC_THICKNESS / 2)
s3d.join(base, blades)
s3d.hole(base, MOUNT_HOLE_DIA, depth=DISC_THICKNESS + BOSS_HEIGHT, on=s3d.ring(4, MOUNT_HOLE_SPACING / 2))