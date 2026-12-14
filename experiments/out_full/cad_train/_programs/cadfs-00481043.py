import sand3d as s3d

PLATE_RADIUS = 75
PLATE_THICKNESS = 3.5
TAB_CENTER_X = 38.41
TAB_CENTER_Y = -64.42
TAB_RADIUS = 10
SMALL_HOLE_RADIUS = 1.6
CENTER_HOLE_RADIUS = 2.6
SLOT_CENTER_X = 35
SLOT_HALF_LENGTH = 14.1
SLOT_WIDTH = 3.7
BOOLEAN_MARGIN = 1

plate = s3d.cylinder("Plate", 2 * PLATE_RADIUS, PLATE_THICKNESS)
tab = s3d.at(s3d.cylinder("Tab", 2 * TAB_RADIUS, PLATE_THICKNESS), x=TAB_CENTER_X, y=TAB_CENTER_Y)
s3d.join(plate, tab)
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=[(-20, 0), (-35, 30), (-50, 0), (-35, -30), (35, 30), (50, 0), (20, 0), (35, -30), (TAB_CENTER_X, TAB_CENTER_Y)])
s3d.hole(plate, 2 * CENTER_HOLE_RADIUS)
slot_profile = s3d.rect(SLOT_WIDTH, 2 * SLOT_HALF_LENGTH)
slot = s3d.extrude("Slot", slot_profile, PLATE_THICKNESS)
slot = s3d.at(slot, x=-SLOT_CENTER_X)
slot2 = s3d.at(s3d.copy(slot), x=SLOT_CENTER_X)
s3d.cut(plate, slot, slot2)