import sand3d as s3d
COVER_DIAMETER = 80.0
COVER_HEIGHT = 30.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
SHELL_THICKNESS = 2.0
FILLET_RADIUS = 3.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_RADIUS = 20.0
POCKET_DIAMETER = 20.0
POCKET_DEPTH = 2.0
cover = s3d.cylinder("Cover", COVER_DIAMETER, COVER_HEIGHT)
s3d.fillet(cover, FILLET_RADIUS, edges="top bottom")
cavity = s3d.cylinder("Cavity", COVER_DIAMETER - 2 * SHELL_THICKNESS, COVER_HEIGHT - 2 * SHELL_THICKNESS)
s3d.fillet(cavity, min(FILLET_RADIUS - SHELL_THICKNESS, SHELL_THICKNESS / 2), edges="top bottom")
s3d.at(cavity, z=SHELL_THICKNESS)
s3d.cut(cover, cavity)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(cover, boss)
s3d.hole(cover, POCKET_DIAMETER, depth=POCKET_DEPTH, on=cover.face("top"))
s3d.hole(cover, MOUNT_HOLE_DIAMETER, on=s3d.ring(3, MOUNT_RADIUS).move(z=COVER_HEIGHT))