import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
RING_HEIGHT = 10.0
SPLIT_WIDTH = 8.0
SPLIT_DEPTH = 5.0
SPLIT_HEIGHT = RING_HEIGHT * 0.6
BOSS_THICKNESS = 4.0
BOSS_WIDTH = 5.0
BOSS_HEIGHT = 6.0
SPRUE_RADIUS = 5.0
CHAMFER_DISTANCE = 0.5

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
ring = s3d.revolve("ring", [(outer_radius, 0), (outer_radius, RING_HEIGHT - CHAMFER_DISTANCE), (outer_radius - CHAMFER_DISTANCE, RING_HEIGHT), (inner_radius + CHAMFER_DISTANCE, RING_HEIGHT), (inner_radius, RING_HEIGHT - CHAMFER_DISTANCE), (inner_radius, 0)])
split_tool = s3d.at(s3d.box("split cut", SPLIT_DEPTH, SPLIT_WIDTH, SPLIT_HEIGHT), x=outer_radius - SPLIT_DEPTH / 2, y=0, z=(RING_HEIGHT - SPLIT_HEIGHT) / 2)
s3d.cut(ring, split_tool)
boss = s3d.at(s3d.box("boss", BOSS_THICKNESS, BOSS_WIDTH, BOSS_HEIGHT), x=outer_radius - BOSS_THICKNESS / 2, y=0, z=(RING_HEIGHT - BOSS_HEIGHT) / 2)
s3d.join(ring, boss)