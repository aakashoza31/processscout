import sand3d as s3d

TROUGH_LEN = 80.0
TROUGH_W = 40.0
TROUGH_H = 30.0
WALL_T = 2.0
BOSS_DIA = 15.0
BOSS_H = 10.0
CHAMFER_SIZE = 4.0
HOLE_DIA = 5.0
HOLE_OFFSET = 12.0

outer = s3d.extrude("OuterShell", s3d.poly([(-TROUGH_LEN / 2, -TROUGH_W / 2 + CHAMFER_SIZE), (-TROUGH_LEN / 2 + CHAMFER_SIZE, -TROUGH_W / 2), (TROUGH_LEN / 2, -TROUGH_W / 2), (TROUGH_LEN / 2, TROUGH_W / 2), (-TROUGH_LEN / 2 + CHAMFER_SIZE, TROUGH_W / 2), (-TROUGH_LEN / 2, TROUGH_W / 2 - CHAMFER_SIZE)]), TROUGH_H)
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(TROUGH_LEN - 2 * WALL_T, TROUGH_W - 2 * WALL_T), TROUGH_H - 2 * WALL_T), z=WALL_T)
s3d.cut(outer, cavity)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_H), z=WALL_T)
s3d.join(outer, boss)
s3d.hole(outer, HOLE_DIA, on=s3d.grid(2, 1, 2 * HOLE_OFFSET))