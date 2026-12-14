import sand3d as s3d
HOUSING_LENGTH = 60.0
OUTER_DIAMETER = 40.0
WALL_THICKNESS = 3.0
LIP_HEIGHT = 5.0
SNAP_TAB_WIDTH = 8.0
SNAP_TAB_THICKNESS = 2.0
SNAP_TAB_LENGTH = 12.0
FILLET_RADIUS = 2.0
VENT_SLOT_WIDTH = 4.0
VENT_SLOT_LENGTH = 30.0
VENT_FROM_TOP = 20.0
inner_diameter = OUTER_DIAMETER - 2 * WALL_THICKNESS
housing = s3d.cylinder("Housing", OUTER_DIAMETER, HOUSING_LENGTH)
cavity = s3d.at(s3d.cylinder("Housing cavity cutter", inner_diameter, HOUSING_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
housing = s3d.cut(housing, cavity)
housing = s3d.fillet(housing, FILLET_RADIUS, edges="all")
vent = s3d.at(s3d.box("Vent cutter", VENT_SLOT_WIDTH, VENT_SLOT_LENGTH, WALL_THICKNESS + 0.2), y=HOUSING_LENGTH / 2 - VENT_FROM_TOP, z=HOUSING_LENGTH - (WALL_THICKNESS + 0.2) / 2)
housing = s3d.cut(housing, vent)
lip = s3d.at(s3d.tube("Front lip", OUTER_DIAMETER, inner_diameter, LIP_HEIGHT), z=HOUSING_LENGTH - 0.1)
cover = s3d.at(s3d.cylinder("Cover base", inner_diameter, SNAP_TAB_THICKNESS), z=HOUSING_LENGTH)
tab = s3d.at(s3d.box("Snap tab", SNAP_TAB_WIDTH, SNAP_TAB_LENGTH, SNAP_TAB_THICKNESS), x=inner_diameter / 2, z=HOUSING_LENGTH)
cover = s3d.join(cover, tab)
s3d.join(housing, lip, cover)