import sand3d as s3d

ARM_LENGTH = 80
ARM_WIDTH = 30
ARM_THICKNESS = 8
TAPER_LENGTH = 20
TAPER_WIDTH = 15
KEYWAY_WIDTH = 6
KEYWAY_LENGTH = 40
KEYWAY_DEPTH = 4
KEYWAY_OFFSET = -15
THROUGH_HOLE_DIA = 5
CHAMFER_DIST = 0.4
BOSS_DIA = 10
BOSS_HEIGHT = 6
BOSS_OFFSET = 30
POCKET_WIDTH = 4
POCKET_HEIGHT = 6
POCKET_DEPTH = 4
POCKET_SPACING = 12

arm = s3d.extrude("arm", s3d.poly([(-15, -40), (15, -40), (15, -20), (0, 40), (-15, 40)]), ARM_THICKNESS)
s3d.pocket(arm, s3d.rect(KEYWAY_WIDTH, KEYWAY_LENGTH), depth=KEYWAY_DEPTH, on=arm.face("top").move(y=KEYWAY_OFFSET))
s3d.hole(arm, THROUGH_HOLE_DIA, on=(0, 0))
boss = s3d.at(s3d.cylinder("boss", BOSS_DIA, BOSS_HEIGHT), y=BOSS_OFFSET, z=ARM_THICKNESS)
s3d.join(arm, boss)
s3d.chamfer(arm, CHAMFER_DIST)

left_a = s3d.at(s3d.box("left_pocket_a", 5, POCKET_WIDTH, POCKET_HEIGHT), x=-12.5, y=-18, z=1)
left_b = s3d.at(s3d.box("left_pocket_b", 5, POCKET_WIDTH, POCKET_HEIGHT), x=-12.5, y=-6, z=1)
left_c = s3d.at(s3d.box("left_pocket_c", 5, POCKET_WIDTH, POCKET_HEIGHT), x=-12.5, y=6, z=1)
left_d = s3d.at(s3d.box("left_pocket_d", 5, POCKET_WIDTH, POCKET_HEIGHT), x=-12.5, y=18, z=1)
s3d.cut(arm, left_a, left_b, left_c, left_d)
right_a = s3d.at(s3d.box("right_pocket_a", 5, POCKET_WIDTH, POCKET_HEIGHT), x=12.5, y=-36, z=1)
right_b = s3d.at(s3d.box("right_pocket_b", 5, POCKET_WIDTH, POCKET_HEIGHT), x=12.5, y=-24, z=1)
s3d.cut(arm, right_a, right_b)