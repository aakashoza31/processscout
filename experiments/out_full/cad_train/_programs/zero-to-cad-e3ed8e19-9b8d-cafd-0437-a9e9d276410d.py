import sand3d as s3d

HOUSING_DIAMETER = 50
HOUSING_LENGTH = 60
WALL_THICKNESS = 5
INNER_DIAMETER = HOUSING_DIAMETER - 2 * WALL_THICKNESS
INNER_FILLET_RADIUS = 2
MOUNTING_TAB_WIDTH = 30
MOUNTING_TAB_LENGTH = 20
MOUNTING_TAB_THICKNESS = 8
COUNTERBORE_DIAMETER = 8
COUNTERBORE_DEPTH = 6
BOLT_HOLE_DIAMETER = 4
SLOT_WIDTH = 4
SLOT_LENGTH = 15
SLOT_SPACING = 12
INTERFERENCE = 0.2

X_SHIFT = -(MOUNTING_TAB_THICKNESS - INTERFERENCE) / 2
housing = s3d.tube("Housing", HOUSING_DIAMETER, INNER_DIAMETER, HOUSING_LENGTH)
s3d.fillet(housing, INNER_FILLET_RADIUS, edges="top bottom")
housing = s3d.at(housing, x=X_SHIFT)
tab_start = HOUSING_DIAMETER / 2 - INTERFERENCE
outer_x = tab_start + MOUNTING_TAB_THICKNESS + X_SHIFT
tab = s3d.box("Mounting tab", MOUNTING_TAB_THICKNESS, MOUNTING_TAB_WIDTH, MOUNTING_TAB_LENGTH)
tab = s3d.at(tab, x=tab_start + MOUNTING_TAB_THICKNESS / 2 + X_SHIFT, z=HOUSING_LENGTH / 2 - MOUNTING_TAB_LENGTH / 2)
hole_frame = s3d.Frame((outer_x, 0, HOUSING_LENGTH / 2 + MOUNTING_TAB_LENGTH / 2), normal=(-1, 0, 0), up=(0, 0, 1))
s3d.hole(tab, BOLT_HOLE_DIAMETER, on=hole_frame)
s3d.hole(tab, BOLT_HOLE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), on=hole_frame)
slot = s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), MOUNTING_TAB_THICKNESS)
slot = s3d.at(slot, x=outer_x, z=HOUSING_LENGTH / 2, ry=-90)
slot_tools = [s3d.at(s3d.copy(slot), y=-SLOT_SPACING), s3d.copy(slot), s3d.at(s3d.copy(slot), y=SLOT_SPACING)]
s3d.delete(slot)
s3d.cut(tab, *slot_tools)
s3d.join(housing, tab)
