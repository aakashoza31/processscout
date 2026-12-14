import sand3d as s3d

HOUSING_WIDTH = 80.0
HOUSING_DEPTH = 60.0
HOUSING_HEIGHT = 30.0
WALL_THICKNESS = 2.0
COVER_THICKNESS = 2.0
CLEARANCE_CUT_DEPTH = 5.0
CLEARANCE_CUT_HEIGHT = 20.0
SNAP_TAB_WIDTH = 6.0
SNAP_TAB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_SPACING = 50.0
CHAMFER_DISTANCE = 0.5

inner_width = HOUSING_WIDTH - 2 * WALL_THICKNESS
inner_depth = HOUSING_DEPTH - 2 * WALL_THICKNESS
inner_height = HOUSING_HEIGHT - WALL_THICKNESS
clearance_extra_depth = WALL_THICKNESS
housing = s3d.box("Housing", HOUSING_WIDTH, HOUSING_DEPTH, HOUSING_HEIGHT)
cavity = s3d.at(s3d.box("Cavity", inner_width, inner_depth, inner_height + WALL_THICKNESS), z=WALL_THICKNESS + inner_height / 2 + WALL_THICKNESS / 2 - (inner_height + WALL_THICKNESS) / 2)
s3d.cut(housing, cavity)
front_cutter = s3d.at(s3d.box("Front clearance", inner_width, CLEARANCE_CUT_DEPTH + clearance_extra_depth, CLEARANCE_CUT_HEIGHT), y=-HOUSING_DEPTH / 2 + (CLEARANCE_CUT_DEPTH + clearance_extra_depth) / 2, z=HOUSING_HEIGHT / 2 - CLEARANCE_CUT_HEIGHT / 2)
s3d.cut(housing, front_cutter)
s3d.hole(housing, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING), depth=HOUSING_HEIGHT + WALL_THICKNESS)
rib_x = s3d.at(s3d.box("Long rib", inner_width, RIB_THICKNESS, RIB_HEIGHT), z=WALL_THICKNESS)
rib_y = s3d.at(s3d.box("Cross rib", RIB_THICKNESS, inner_depth, RIB_HEIGHT), z=WALL_THICKNESS)
s3d.join(housing, rib_x, rib_y)
cover_height = HOUSING_HEIGHT - 2 * WALL_THICKNESS
cover_y = HOUSING_DEPTH / 2 - WALL_THICKNESS - COVER_THICKNESS / 2
cover = s3d.at(s3d.box("Cover", inner_width, COVER_THICKNESS, cover_height), y=cover_y, z=WALL_THICKNESS + 0.2)
s3d.join(housing, cover)
snap_tab_z = WALL_THICKNESS + cover_height - SNAP_TAB_HEIGHT / 2
snap_tab = s3d.at(s3d.box("Snap tab", inner_width, SNAP_TAB_HEIGHT, COVER_THICKNESS), y=cover_y, z=snap_tab_z + 0.2)
s3d.join(housing, snap_tab)
s3d.chamfer(housing, CHAMFER_DISTANCE, angle=45)