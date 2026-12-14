import sand3d as s3d
PROFILE_LEN = 100.0
PROFILE_W = 70.0
PROFILE_H = 30.0
WALL_T = 3.0
RIB_W = 4.0
RIB_H = 6.0
RIB_THICK = 2.0
CHUTE_W = 30.0
CHUTE_D = 8.0
CHUTE_LEN = 20.0
CHAMFER = 2.0

outer = s3d.extrude("Outer shell", s3d.poly([(-PROFILE_LEN / 2, -PROFILE_W / 2), (PROFILE_LEN / 2, -PROFILE_W / 2), (PROFILE_LEN / 2, PROFILE_W / 2 - CHAMFER), (PROFILE_LEN / 2 - CHAMFER, PROFILE_W / 2), (-PROFILE_LEN / 2 + CHAMFER, PROFILE_W / 2), (-PROFILE_LEN / 2, PROFILE_W / 2 - CHAMFER)]), PROFILE_H)
s3d.pocket(outer, s3d.rect(PROFILE_LEN - 2 * WALL_T, PROFILE_W - 2 * WALL_T), depth=PROFILE_H - WALL_T, on=outer.face("top"))
s3d.pocket(outer, s3d.rect(CHUTE_W, CHUTE_D), depth=CHUTE_LEN + WALL_T, on=s3d.Frame((0, PROFILE_W / 2, PROFILE_H / 2), normal=(0, 1, 0), up=(0, 0, 1)))