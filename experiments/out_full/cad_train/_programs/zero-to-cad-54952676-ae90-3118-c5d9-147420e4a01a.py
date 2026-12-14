import sand3d as s3d
HEX_FLAT = 80
FLANGE_THICKNESS = 8
BOSS_DIA = 30
BOSS_HEIGHT = 12
HOLE_DIA = 8
HOLE_OFFSET_MARGIN = 5
SLOT_LENGTH = 20
SLOT_WIDTH = 8
CHAMFER_DIST = 2
HEX_RADIUS = HEX_FLAT / (3**0.5)
POLYGON_DIAMETER = HEX_RADIUS
base = s3d.extrude("flange", s3d.polygon(6, POLYGON_DIAMETER), FLANGE_THICKNESS)
slot = s3d.at(s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, FLANGE_THICKNESS), x=HEX_RADIUS / 2)
s3d.cut(base, slot)
boss = s3d.cylinder("boss", BOSS_DIA, BOSS_HEIGHT)
s3d.chamfer(boss, CHAMFER_DIST, edges="top", angle=45)
s3d.join(base, boss)