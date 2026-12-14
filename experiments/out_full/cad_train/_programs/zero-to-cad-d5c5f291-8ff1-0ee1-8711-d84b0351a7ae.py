import sand3d as s3d

OUTER_DIAMETER = 80.0
HOUSING_LENGTH = 50.0
WALL_THICKNESS = 6.0
BORE_DIAMETER = 30.0
ENTRY_FILLET_RADIUS = 4.0
SET_SCREW_DIAMETER = 5.0
SET_SCREW_WIDTH = 8.0
SET_SCREW_DEPTH = 12.0
SET_SCREW_SPACING_ANGLE = 120.0
SET_SCREW_OFFSET_FROM_END = 10.0

housing = s3d.cylinder("Housing", OUTER_DIAMETER, HOUSING_LENGTH)
s3d.fillet(housing, ENTRY_FILLET_RADIUS, edges="bottom")
s3d.pocket(housing, s3d.circle(OUTER_DIAMETER - 2 * WALL_THICKNESS), depth=HOUSING_LENGTH - WALL_THICKNESS, on=housing.face("top"))
s3d.hole(housing, BORE_DIAMETER, depth=WALL_THICKNESS, on=housing.face("bottom"))
slot = s3d.box("Slot cutter", SET_SCREW_WIDTH, WALL_THICKNESS + 0.1, SET_SCREW_DEPTH)
slot = s3d.at(slot, z=SET_SCREW_OFFSET_FROM_END - SET_SCREW_DEPTH / 2)
s3d.cut(housing, s3d.at(slot, on=s3d.ring(3, OUTER_DIAMETER / 2 - WALL_THICKNESS / 2, angle=360)))