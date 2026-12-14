import sand3d as s3d

HEX_FLAT_TO_CENTER = 5.0
HEX_BOSS_HEIGHT = 4.0
CHAMFER_LEN = 0.8

boss = s3d.extrude("HexBoss", s3d.polygon(6, 2 * HEX_FLAT_TO_CENTER), HEX_BOSS_HEIGHT)
s3d.chamfer(boss, CHAMFER_LEN, edges="all")