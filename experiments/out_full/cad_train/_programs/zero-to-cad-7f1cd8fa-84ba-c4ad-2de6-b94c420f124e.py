import sand3d as s3d

HOUSING_WIDTH = 80.0
HOUSING_DEPTH = 50.0
HOUSING_HEIGHT = 30.0
WALL_THICKNESS = 2.0
RIB_HEIGHT = HOUSING_HEIGHT - 2 * WALL_THICKNESS
RIB_WIDTH = 6.0
RIB_THICKNESS = WALL_THICKNESS
RIB_SPACING = 12.0
CHAMFER_SIZE = 1.0

housing = s3d.at(s3d.box("housing", HOUSING_WIDTH, HOUSING_DEPTH, HOUSING_HEIGHT), z=19.0)
inner = s3d.at(s3d.box("inner cutter", HOUSING_WIDTH - 2 * WALL_THICKNESS, HOUSING_DEPTH - 2 * WALL_THICKNESS, HOUSING_HEIGHT + 2 * WALL_THICKNESS), z=17.0)
s3d.cut(housing, inner)
rib_lower = s3d.at(s3d.box("rib lower", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), y=HOUSING_DEPTH / 2 + RIB_THICKNESS / 2, z=0.0)
rib_upper = s3d.at(s3d.box("rib upper", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), y=HOUSING_DEPTH / 2 + RIB_THICKNESS / 2, z=12.0)
s3d.join(housing, rib_lower, rib_upper)
s3d.chamfer(housing, CHAMFER_SIZE, angle=30.0)