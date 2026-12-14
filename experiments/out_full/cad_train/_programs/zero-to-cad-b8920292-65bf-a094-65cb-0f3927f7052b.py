import sand3d as s3d

BLOCK_LENGTH = 60.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 30.0
WALL_THICKNESS = 4.0
BEARING_DIAMETER = 18.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 10.0
RIB_HOLE_RADIUS = 2.0
RIB_LENGTH = 6.0
CHAMFER_DISTANCE = 1.0

inner_length = BLOCK_LENGTH - 2 * WALL_THICKNESS
inner_width = BLOCK_WIDTH - 2 * WALL_THICKNESS
inner_height = BLOCK_HEIGHT - 2 * WALL_THICKNESS
rib_overlap = WALL_THICKNESS / 100
rib_total_length = RIB_LENGTH + rib_overlap
base = s3d.box("base", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
cavity = s3d.at(s3d.box("cavity", inner_length, inner_width, inner_height), z=WALL_THICKNESS)
s3d.cut(base, cavity)
s3d.hole(base, BEARING_DIAMETER, on=s3d.Frame((0, 0, BLOCK_HEIGHT - WALL_THICKNESS)), depth=WALL_THICKNESS * 2)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=30)

rib = s3d.box("rib", rib_total_length, RIB_WIDTH, RIB_HEIGHT)
rib = s3d.at(rib, x=BLOCK_LENGTH / 2 + RIB_LENGTH / 2 - rib_overlap / 2, z=BLOCK_HEIGHT / 2 - RIB_HEIGHT / 2)
rib_neg_x = s3d.transform(s3d.copy(rib), mirror="x")
rib_pos_y = s3d.at(s3d.box("rib_y", RIB_WIDTH, rib_total_length, RIB_HEIGHT), y=BLOCK_WIDTH / 2 + RIB_LENGTH / 2 - rib_overlap / 2, z=BLOCK_HEIGHT / 2 - RIB_HEIGHT / 2)
rib_neg_y = s3d.transform(s3d.copy(rib_pos_y), mirror="y")
s3d.join(base, rib, rib_neg_x, rib_pos_y, rib_neg_y)
s3d.hole(base, RIB_HOLE_RADIUS * 2, on=s3d.Frame((BLOCK_LENGTH / 2 + RIB_LENGTH / 2, 0, BLOCK_HEIGHT / 2), normal=(1, 0, 0)), depth=RIB_LENGTH + WALL_THICKNESS)
s3d.hole(base, RIB_HOLE_RADIUS * 2, on=s3d.Frame((-BLOCK_LENGTH / 2 - RIB_LENGTH / 2, 0, BLOCK_HEIGHT / 2), normal=(-1, 0, 0)), depth=RIB_LENGTH + WALL_THICKNESS)
s3d.hole(base, RIB_HOLE_RADIUS * 2, on=s3d.Frame((0, BLOCK_WIDTH / 2 + RIB_LENGTH / 2, BLOCK_HEIGHT / 2), normal=(0, 1, 0)), depth=RIB_LENGTH + WALL_THICKNESS)
s3d.hole(base, RIB_HOLE_RADIUS * 2, on=s3d.Frame((0, -BLOCK_WIDTH / 2 - RIB_LENGTH / 2, BLOCK_HEIGHT / 2), normal=(0, -1, 0)), depth=RIB_LENGTH + WALL_THICKNESS)