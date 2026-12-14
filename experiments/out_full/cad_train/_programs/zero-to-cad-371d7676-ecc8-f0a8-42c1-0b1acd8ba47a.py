import sand3d as s3d
OUTER_DIAMETER = 80.0
COVER_HEIGHT = 30.0
SHELL_THICKNESS = 2.0
RECESS_DEPTH = 6.0
RECESS_DIAMETER = 60.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 8.0
FILLET_RADIUS = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0
MOUNT_HOLE_COUNT = 4
cover = s3d.at(s3d.cylinder("Valve cover", OUTER_DIAMETER, COVER_HEIGHT), z=RECESS_DEPTH)
cavity = s3d.at(s3d.cylinder("Interior cavity cutter", OUTER_DIAMETER - 2 * SHELL_THICKNESS, COVER_HEIGHT - SHELL_THICKNESS), z=RECESS_DEPTH + SHELL_THICKNESS)
cover = s3d.cut(cover, cavity)
recess = s3d.at(s3d.cylinder("Underside recess cutter", RECESS_DIAMETER, RECESS_DEPTH), z=RECESS_DEPTH)
cover = s3d.cut(cover, recess)
boss = s3d.at(s3d.cylinder("Central boss", BOSS_DIAMETER, BOSS_HEIGHT), z=0)
cover = s3d.join(cover, boss)
cover = s3d.hole(cover, MOUNT_HOLE_DIAMETER, depth=COVER_HEIGHT + BOSS_HEIGHT + RECESS_DEPTH, on=s3d.ring(MOUNT_HOLE_COUNT, OUTER_DIAMETER / 2 - MOUNT_HOLE_OFFSET, on=cover.face("top")))