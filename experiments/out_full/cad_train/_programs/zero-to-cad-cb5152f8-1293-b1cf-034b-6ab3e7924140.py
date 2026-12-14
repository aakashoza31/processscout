import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 60.0
HOUSING_HEIGHT = 70.0
WALL_THICKNESS = 5.0
BORE_TOP_DIA = 20.0
BORE_BOTTOM_DIA = 40.0
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIA = 6.0
MOUNT_ROWS = 2
MOUNT_COLS = 3
MOUNT_SPACING_X = 30.0
MOUNT_SPACING_Y = 20.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 20.0
RIB_SPACING = 10.0
RIB_LENGTH = HOUSING_HEIGHT - 2 * WALL_THICKNESS
CUTTER_EXTRA = WALL_THICKNESS
FRONT_CUTTER_DEPTH = OUTER_DEPTH + 2 * CUTTER_EXTRA
LIP_RADIUS = BORE_BOTTOM_DIA / 2 + WALL_THICKNESS

housing = s3d.box("housing", OUTER_WIDTH, OUTER_DEPTH, HOUSING_HEIGHT)
bore = s3d.cone("tapered_bore", BORE_TOP_DIA, HOUSING_HEIGHT + 2 * CUTTER_EXTRA, d2=BORE_BOTTOM_DIA)
bore = s3d.at(bore, z=-CUTTER_EXTRA)
s3d.cut(housing, bore)
s3d.hole(housing, MOUNT_HOLE_DIA, depth=FRONT_CUTTER_DEPTH, on=s3d.grid(MOUNT_COLS, MOUNT_ROWS, MOUNT_SPACING_X, MOUNT_SPACING_Y).turn(rx=90).move(y=OUTER_DEPTH / 2, z=WALL_THICKNESS))
rib = s3d.box("interior_rib", RIB_THICKNESS, RIB_HEIGHT, RIB_LENGTH)
rib = s3d.at(rib, x=OUTER_WIDTH / 2 - WALL_THICKNESS - RIB_THICKNESS / 2, z=WALL_THICKNESS)
rib_other = s3d.transform(s3d.copy(rib), mirror="x")
s3d.join(housing, rib, rib_other)
lip = s3d.cylinder("reinforcing_lip", LIP_RADIUS * 2, WALL_THICKNESS)
s3d.fillet(lip, FILLET_RADIUS, edges="top bottom")
lip = s3d.at(lip, z=0)
s3d.join(housing, lip)
