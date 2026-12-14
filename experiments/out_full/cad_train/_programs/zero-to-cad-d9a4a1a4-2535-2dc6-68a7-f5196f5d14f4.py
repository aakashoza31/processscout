import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 8.0
HOUSING_LENGTH = 60.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 6.0
POCKET_HEIGHT = 20.0
POCKET_CENTER_Z = 40.0
THREAD_DIAMETER = 10.0
INSERT_DEPTH = 15.0
CHAMFER_LEN = 2.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
housing = s3d.revolve("Housing", [(inner_radius + CHAMFER_LEN, 0), (outer_radius - CHAMFER_LEN, 0), (outer_radius, CHAMFER_LEN), (outer_radius, HOUSING_LENGTH), (inner_radius, HOUSING_LENGTH), (inner_radius, CHAMFER_LEN)])
pocket = s3d.box("PocketCutter", POCKET_WIDTH, POCKET_DEPTH, POCKET_HEIGHT)
pocket = s3d.at(pocket, x=outer_radius - POCKET_DEPTH / 2, z=POCKET_CENTER_Z - POCKET_HEIGHT / 2)
s3d.cut(housing, pocket)