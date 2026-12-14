import sand3d as s3d
WIDTH = 80.0
HEIGHT = 60.0
THICKNESS = 5.0
EDGE_BEVEL = 2.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 8.0
HEX_RADIUS = 4.0
RIB_THICKNESS = 1.0
RIB_HEIGHT = 2.0
plate = s3d.extrude("plate", s3d.rect(WIDTH, HEIGHT, chamfer=EDGE_BEVEL), THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=0)
s3d.join(plate, boss)
inner_width = WIDTH - 2 * EDGE_BEVEL - 2 * RIB_THICKNESS
inner_height = HEIGHT - 2 * EDGE_BEVEL - 2 * RIB_THICKNESS
long_rib = s3d.at(s3d.box("longitudinal rib", inner_width, RIB_THICKNESS, RIB_HEIGHT), z=BOSS_HEIGHT)
s3d.join(plate, long_rib)
cross_rib = s3d.at(s3d.box("cross rib", RIB_THICKNESS, inner_height, RIB_HEIGHT), z=BOSS_HEIGHT + RIB_HEIGHT)
s3d.join(plate, cross_rib)
