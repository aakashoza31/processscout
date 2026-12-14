import sand3d as s3d

OUTER_DIA = 80.0
INNER_DIA = 30.0
PLATE_THK = 6.0
NOTCH_WIDTH = 10.0
NOTCH_DEPTH = 4.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_RADIUS = 25.0
MOUNT_HOLE_COUNT = 4
BOSS_DIA = 20.0
BOSS_HT = 12.0
KNURL_DIA = 2.0
KNURL_HT = 1.0
KNURL_SPACING = 5.0
BOTTOM_POCKET_WIDTH = 6.0
BOTTOM_POCKET_DEPTH = 3.0
BOTTOM_POCKET_SPACING = 20.0
CHAMFER = 0.2

base = s3d.cylinder("Washer", OUTER_DIA, PLATE_THK)
s3d.hole(base, INNER_DIA)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))
notch = s3d.at(s3d.box("Notch", NOTCH_WIDTH, NOTCH_DEPTH, PLATE_THK), x=OUTER_DIA / 2 - NOTCH_WIDTH / 2)
s3d.cut(base, notch)
boss_x = -(OUTER_DIA / 2 - BOSS_DIA / 2 - 5.0)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_HT), x=boss_x, z=PLATE_THK)
s3d.join(base, boss)
s3d.chamfer(base, CHAMFER, edges="top", angle=30)
pockets = s3d.at(s3d.box("Bottom pocket", BOTTOM_POCKET_WIDTH, BOTTOM_POCKET_DEPTH, PLATE_THK / 2), on=s3d.grid(int(OUTER_DIA / BOTTOM_POCKET_SPACING), int(OUTER_DIA / BOTTOM_POCKET_SPACING), BOTTOM_POCKET_SPACING, BOTTOM_POCKET_SPACING))
s3d.cut(base, pockets)
knurls = s3d.at(s3d.cylinder("Knurl cutter", KNURL_DIA, KNURL_HT), on=s3d.grid(int((OUTER_DIA - 2 * KNURL_SPACING) / KNURL_SPACING), int((OUTER_DIA - 2 * KNURL_SPACING) / KNURL_SPACING), KNURL_SPACING, KNURL_SPACING).move(x=boss_x), z=PLATE_THK + BOSS_HT - KNURL_HT)
s3d.cut(base, knurls)