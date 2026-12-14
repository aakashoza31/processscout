import sand3d as s3d

OUTER_DIA = 80.0
INNER_DIA = 30.0
PLATE_THK = 8.0
CENTRAL_HOLE_DIA = 20.0
CHAMFER_DIST = 1.0
HEX_FLAT = 12.0
NUM_HEX = 12
EDGE_MARGIN = 5.0
RIB_WIDTH = 5.0
RIB_THICKNESS = 4.0
RIB_COUNT = 4
BOSS_DIA = 10.0
BOSS_H = 4.0

base = s3d.cylinder("Base", OUTER_DIA, PLATE_THK)
s3d.hole(base, CENTRAL_HOLE_DIA)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIA, BOSS_H), z=PLATE_THK)
s3d.join(base, boss)
rib_radius = (INNER_DIA + OUTER_DIA) / 4
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, PLATE_THK), on=s3d.ring(RIB_COUNT, rib_radius))
s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER_DIST, angle=45)