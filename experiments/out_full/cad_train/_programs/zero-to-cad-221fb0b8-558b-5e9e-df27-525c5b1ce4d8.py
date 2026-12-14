import sand3d as s3d

OUTER_DIA = 80.0
INNER_DIA = 40.0
THICKNESS = 12.0
BOSS_DIA = 20.0
BOSS_HEIGHT = 5.0
CHAMFER = 0.5
RIB_COUNT = 8
RIB_WIDTH = 4.0
RIB_HEIGHT = 8.0
RIB_CLEARANCE = 2.0

outer = s3d.extrude("ring", s3d.circle(OUTER_DIA), THICKNESS)
s3d.hole(outer, INNER_DIA)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIA, BOSS_HEIGHT), x=INNER_DIA / 2 + BOSS_DIA / 2, z=THICKNESS - BOSS_HEIGHT / 2)
s3d.join(outer, boss)
radial_length = OUTER_DIA / 2 - INNER_DIA / 2 + 2 * RIB_CLEARANCE
rib_center_radius = INNER_DIA / 2 + RIB_CLEARANCE + radial_length / 2
rib = s3d.at(s3d.box("rib", radial_length, RIB_WIDTH, RIB_HEIGHT), z=(THICKNESS - RIB_HEIGHT) / 2)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_center_radius))
s3d.join(outer, ribs)
s3d.chamfer(outer, CHAMFER, edges="top")