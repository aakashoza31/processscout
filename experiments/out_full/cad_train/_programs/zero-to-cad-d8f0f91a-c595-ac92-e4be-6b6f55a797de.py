import sand3d as s3d

PLATE_WIDTH = 100.0
PLATE_DEPTH = 80.0
PLATE_THICKNESS = 6.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 8.0
SLOT_OUTER_RADIUS = 45.0
SLOT_INNER_RADIUS = 40.0
HOLE_RADIUS = 4.0
HOLE_CIRCLE_RADIUS = 35.0
HOLE_COUNT = 7
EDGE_CHAMFER = 0.8
BOSS_CHAMFER = 0.5
SLOT_DEPTH = PLATE_THICKNESS / 2

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
boss = s3d.revolve("boss", [(0, 0), (BOSS_DIAMETER / 2, 0), (BOSS_DIAMETER / 2, BOSS_HEIGHT - BOSS_CHAMFER), (BOSS_DIAMETER / 2 - BOSS_CHAMFER, BOSS_HEIGHT), (0, BOSS_HEIGHT)])
boss = s3d.at(boss, z=PLATE_THICKNESS)
s3d.join(plate, boss)
pocket = s3d.extrude("annular pocket tool", s3d.circle(SLOT_OUTER_RADIUS * 2), SLOT_DEPTH)
inner = s3d.extrude("pocket inner", s3d.circle(SLOT_INNER_RADIUS * 2), SLOT_DEPTH)
s3d.cut(pocket, inner)
pocket = s3d.at(pocket, z=PLATE_THICKNESS - SLOT_DEPTH)
s3d.cut(plate, pocket)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS))