import sand3d as s3d
HOUSING_LENGTH = 80.0
HOUSING_WIDTH = 50.0
HOUSING_HEIGHT = 20.0
WALL_THICKNESS = 2.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 12.0
RIB_SPACING = 8.0
COVER_THICKNESS = 2.0
COVER_CLEARANCE = 0.2
SNAP_TAB_WIDTH = 5.0
SNAP_TAB_HEIGHT = 6.0
RIM_FILLET_RADIUS = 1.5
CHAMFER_DISTANCE = 0.5
inner_length = HOUSING_LENGTH - 2 * WALL_THICKNESS
inner_width = HOUSING_WIDTH - 2 * WALL_THICKNESS
cover_length = HOUSING_LENGTH + 2 * COVER_CLEARANCE
cover_width = HOUSING_WIDTH + 2 * COVER_CLEARANCE
rib_span = inner_width + 2 * RIB_THICKNESS
housing = s3d.box("housing", HOUSING_LENGTH, HOUSING_WIDTH, HOUSING_HEIGHT)
cavity = s3d.at(s3d.box("cavity", inner_length, inner_width, HOUSING_HEIGHT * 2), z=-HOUSING_HEIGHT / 2)
s3d.cut(housing, cavity)
wall = s3d.at(s3d.box("rib wall", RIB_THICKNESS, rib_span, inner_length), z=WALL_THICKNESS + RIB_HEIGHT / 2)
cover = s3d.at(s3d.box("cover", cover_length, cover_width, COVER_THICKNESS), z=HOUSING_HEIGHT - COVER_THICKNESS)
tab = s3d.at(s3d.box("snap tab", SNAP_TAB_WIDTH, SNAP_TAB_HEIGHT, COVER_THICKNESS), x=cover_length / 2 - SNAP_TAB_WIDTH / 2, z=HOUSING_HEIGHT - COVER_THICKNESS)
s3d.join(housing, wall, cover, tab)