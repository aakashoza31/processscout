import sand3d as s3d

R_OUTER = 45.0
THICKNESS_HOUSING = 12.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 3.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 8.0
MOUNTING_HOLE_DIA = 4.0
HOLE_OFFSET_RADIUS = 30.0
CHAMFER_SIZE = 0.8
RIB_HEIGHT = 7.2
RIB_WIDTH = 4.0
RIB_THICKNESS = 2.0

groove_inner_radius = R_OUTER - GROOVE_WIDTH
base = s3d.cylinder("Housing", 2 * R_OUTER, THICKNESS_HOUSING)
groove = s3d.tube("Top annular groove", 2 * R_OUTER, 2 * groove_inner_radius, GROOVE_DEPTH)
groove = s3d.at(groove, z=THICKNESS_HOUSING - GROOVE_DEPTH)
s3d.cut(base, groove)
boss = s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
boss = s3d.at(boss, z=THICKNESS_HOUSING)
s3d.join(base, boss)
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT, chamfer=CHAMFER_SIZE), RIB_THICKNESS)
rib = s3d.at(rib, z=THICKNESS_HOUSING / 2 - RIB_THICKNESS)
s3d.join(base, rib)
s3d.hole(base, MOUNTING_HOLE_DIA, depth=THICKNESS_HOUSING + BOSS_HEIGHT + 2, on=s3d.ring(4, HOLE_OFFSET_RADIUS, start=0, angle=360))