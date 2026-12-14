import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 15.0
BOSS_HEIGHT = 8.0
RIB_COUNT = 8
RIB_WIDTH = 5.0
RIB_HEIGHT = 6.0
RIB_OVERLAP = 0.5
CHAMFER_SIZE = 1.0

inner_radius = INNER_DIAMETER / 2
outer_radius = OUTER_DIAMETER / 2
wall_thickness = outer_radius - inner_radius
boss_radius = inner_radius + wall_thickness / 4
rib_center = outer_radius + RIB_HEIGHT / 2 - RIB_OVERLAP

base = s3d.tube("base", OUTER_DIAMETER, INNER_DIAMETER, THICKNESS)
boss = s3d.cylinder("boss", boss_radius * 2, BOSS_HEIGHT)
s3d.join(base, boss)
ribs = s3d.box("rib", RIB_HEIGHT, RIB_WIDTH, THICKNESS)
ribs = s3d.at(ribs, x=rib_center, on=s3d.ring(RIB_COUNT, 0))
s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")