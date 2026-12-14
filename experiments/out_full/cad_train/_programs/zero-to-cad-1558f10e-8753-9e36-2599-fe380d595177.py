import sand3d as s3d
OUTER_RADIUS = 45.0
INNER_RADIUS = 20.0
SHROUD_HEIGHT = 30.0
WALL_THICKNESS = 3.0
SPLIT_GAP = 0.5
CHAMFER_SIZE = 1.0
BOLT_HOLE_DIA = 4.0
NUM_BOLTS = 6
BOLT_PATTERN_RADIUS = 35.0
RIB_DIA = 10.0
RIB_HEIGHT = 10.0

shroud = s3d.tube("Shroud", OUTER_RADIUS * 2, INNER_RADIUS * 2, SHROUD_HEIGHT)
split_tool = s3d.box("Split cutter", SPLIT_GAP, OUTER_RADIUS * 4, SHROUD_HEIGHT)
s3d.cut(shroud, s3d.at(split_tool, z=-SHROUD_HEIGHT / 2))
s3d.hole(shroud, BOLT_HOLE_DIA, depth=SHROUD_HEIGHT, on=s3d.ring(NUM_BOLTS, BOLT_PATTERN_RADIUS))
boss = s3d.at(s3d.cylinder("Reinforcement boss", RIB_DIA, RIB_HEIGHT), x=INNER_RADIUS - WALL_THICKNESS / 2, z=SHROUD_HEIGHT / 2 - RIB_HEIGHT)
s3d.join(shroud, boss)