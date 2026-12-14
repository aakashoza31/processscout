import sand3d as s3d

OUTER_RADIUS = 45.0
BASE_THICKNESS = 8.0
WALL_THICKNESS = 2.0
BOSS_DIAMETER = 88.0
BOSS_HEIGHT = 6.0
HOLE_DIAMETER = 8.0
HOLE_DEPTH = 5.0
HOLE_OFFSET = OUTER_RADIUS * 0.5
SLOT_WIDTH = 4.0
SLOT_LENGTH = 15.0
SLOT_DEPTH = BASE_THICKNESS - 1.0
RIB_WIDTH = 4.0
RIB_THICKNESS = 2.0
BEVEL_DISTANCE = 0.5
OVERLAP = 1.0

shell = s3d.extrude("annular shell", s3d.circle(OUTER_RADIUS * 2), BASE_THICKNESS)
s3d.hole(shell, (OUTER_RADIUS - WALL_THICKNESS) * 2)
s3d.pocket(shell, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=SLOT_DEPTH, on=[s3d.Frame((OUTER_RADIUS - WALL_THICKNESS / 2, 0, BASE_THICKNESS)), s3d.Frame((-(OUTER_RADIUS - WALL_THICKNESS / 2), 0, BASE_THICKNESS))])
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_THICKNESS - OVERLAP)
s3d.join(shell, boss)
s3d.hole(shell, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(2, 2, HOLE_OFFSET * 2, HOLE_OFFSET * 2).move(z=BASE_THICKNESS - OVERLAP + BOSS_HEIGHT))
rib_bottom = BASE_THICKNESS + BOSS_HEIGHT - OVERLAP
rib_z = rib_bottom
rib_a = s3d.at(s3d.box("longitudinal rib", RIB_WIDTH, OUTER_RADIUS * 2, RIB_THICKNESS), z=rib_z)
rib_b = s3d.at(s3d.box("transverse rib", OUTER_RADIUS * 2, RIB_WIDTH, RIB_THICKNESS), z=rib_z)
s3d.join(shell, rib_a, rib_b)
s3d.chamfer(shell, BEVEL_DISTANCE, edges="side", angle=20)