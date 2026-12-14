import sand3d as s3d

COVER_DIAMETER = 80.0
COVER_THICKNESS = 6.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 4.0
CSK_OUTER_DIA = 12.0
CSK_DEPTH = 3.0
SCREW_HOLE_DIA = 6.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_RADIUS = 30.0
MOUNT_HOLE_COUNT = 4
CHAMFER_DIST = 0.8
POCKET_DEPTH = 0.8
POCKET_W = BOSS_DIAMETER * 0.6
POCKET_L = BOSS_DIAMETER * 0.4

cover = s3d.cylinder("cover", COVER_DIAMETER, COVER_THICKNESS)
s3d.chamfer(cover, CHAMFER_DIST, edges="top bottom", angle=45)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=COVER_THICKNESS)
s3d.join(cover, boss)
s3d.hole(cover, SCREW_HOLE_DIA, depth=COVER_THICKNESS + BOSS_HEIGHT + 2 * CHAMFER_DIST)
s3d.hole(cover, SCREW_HOLE_DIA, csk=(CSK_OUTER_DIA, 90))
s3d.hole(cover, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))
s3d.pocket(cover, s3d.rect(POCKET_W, POCKET_L), depth=POCKET_DEPTH, on=cover.face("bottom"))