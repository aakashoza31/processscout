import sand3d as s3d

HEX_FLAT_TO_FLAT = 80
PLATE_THICKNESS = 8
BOSS_DIAMETER = 30
BOSS_HEIGHT = 12
RIB_OFFSET = 5
RIB_HEIGHT = 5
CHAMFER_SIZE = 1
HOLE_DIAMETER = 5

BASE_RADIUS = HEX_FLAT_TO_FLAT / 2
RIB_DIAMETER = HEX_FLAT_TO_FLAT - 2 * RIB_OFFSET
BOSS_BOTTOM = PLATE_THICKNESS + RIB_HEIGHT

base = s3d.at(s3d.extrude("base", s3d.polygon(6, HEX_FLAT_TO_FLAT), PLATE_THICKNESS), rz=30)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(6, BASE_RADIUS, start=30))
rib = s3d.at(s3d.extrude("rib", s3d.polygon(6, RIB_DIAMETER), RIB_HEIGHT), z=PLATE_THICKNESS, rz=30)
s3d.chamfer(rib, CHAMFER_SIZE, edges="side")
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BOSS_BOTTOM)
s3d.join(base, rib, boss)