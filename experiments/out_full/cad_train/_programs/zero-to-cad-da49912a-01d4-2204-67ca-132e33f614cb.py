import sand3d as s3d

OUTER_DIAMETER = 40.0
WALL_THICKNESS = 4.0
TOTAL_LENGTH = 70.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 20.0
BASE_EXTENSION = 0.2
BASE_THICKNESS = 1.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 2.0
GROOVE_POSITION = TOTAL_LENGTH / 2 - GROOVE_WIDTH / 2
CHAMFER_DISTANCE = 2.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
base_radius = inner_radius + BASE_EXTENSION
body = s3d.tube("body", OUTER_DIAMETER, inner_radius * 2, TOTAL_LENGTH)
base = s3d.cylinder("base", base_radius * 2, BASE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(body, base, boss)
groove = s3d.at(s3d.cylinder("groove", (outer_radius - GROOVE_DEPTH) * 2, GROOVE_WIDTH), z=GROOVE_POSITION)
s3d.cut(body, groove)
chamfer_cut = s3d.at(s3d.cylinder("chamfer_cut", (outer_radius + CHAMFER_DISTANCE) * 2, CHAMFER_DISTANCE + WALL_THICKNESS), z=TOTAL_LENGTH - CHAMFER_DISTANCE)
s3d.cut(body, chamfer_cut)
