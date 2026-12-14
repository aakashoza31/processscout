import sand3d as s3d

COUPLER_LENGTH = 80.0
OUTER_RADIUS = 20.0
INNER_DIAMETER = 12.0
GROOVE_WIDTH = 10.0
GROOVE_DEPTH = 4.0
GROOVE_EXTRA = 2.0
COUNTERSINK_DIAMETER = 8.0
COUNTERSINK_ANGLE = 82.0
COUNTERSINK_DEPTH = 5.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 30.0
MOUNT_HOLE_OFFSET = 15.0
BOSS_WIDTH = 30.0
BOSS_DEPTH = 20.0
BOSS_HEIGHT = 10.0
CHAMFER_SIZE = 1.0

groove_profile = s3d.rect(GROOVE_DEPTH, GROOVE_WIDTH - 0.4)
body = s3d.cylinder("Coupler", OUTER_RADIUS * 2, COUPLER_LENGTH)
s3d.hole(body, INNER_DIAMETER)
groove = s3d.at(s3d.extrude("Longitudinal groove", groove_profile, COUPLER_LENGTH + GROOVE_EXTRA), x=OUTER_RADIUS)
s3d.cut(body, groove)
side_frame = s3d.Frame((-OUTER_RADIUS, 0, COUPLER_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(body, COUNTERSINK_DIAMETER, depth=OUTER_RADIUS * 2 + GROOVE_DEPTH, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE), on=side_frame)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.Frame((0, MOUNT_HOLE_OFFSET, COUPLER_LENGTH)))
boss = s3d.extrude("Boss", s3d.rect(BOSS_WIDTH, BOSS_DEPTH), BOSS_HEIGHT)
boss = s3d.chamfer(boss, CHAMFER_SIZE, edges="top")
boss = s3d.at(boss, z=COUPLER_LENGTH)
s3d.join(body, boss)