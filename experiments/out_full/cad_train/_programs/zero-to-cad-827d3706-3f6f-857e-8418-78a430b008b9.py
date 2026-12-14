import sand3d as s3d
OUTER_DIAMETER = 30.0
INNER_DIAMETER = 12.0
LENGTH = 15.0
WALL_THICKNESS = 3.0
RIDGE_HEIGHT = 1.5
RIDGE_FILLET = 0.6
TAB_WIDTH = 6.0
TAB_HEIGHT = 4.0
VENT_SLOT_WIDTH = 2.0
VENT_SLOT_LENGTH = 10.0
VENT_ANGLE_SPACING = 30.0
retainer = s3d.cylinder("Retainer", OUTER_DIAMETER, LENGTH)
s3d.fillet(retainer, RIDGE_FILLET, edges="top bottom")
tabs = s3d.at(s3d.box("Mounting tab", TAB_WIDTH, TAB_HEIGHT, LENGTH), on=[s3d.Frame((14.25, 0, 0)), s3d.Frame((-14.25, 0, 0))])
s3d.join(retainer, tabs)
# Each group gives four axis-aligned cutters at successive 30 degree positions on the 13.5 mm radius.
SLOT_CENTERS_A = [(13.50, 0, 7.5), (11.69, 6.75, 7.5), (6.75, 11.69, 7.5), (0, 13.50, 7.5)]
SLOT_CENTERS_B = [(-6.75, 11.69, 7.5), (-11.69, 6.75, 7.5), (-13.50, 0, 7.5), (-11.69, -6.75, 7.5)]
SLOT_CENTERS_C = [(-6.75, -11.69, 7.5), (0, -13.50, 7.5), (6.75, -11.69, 7.5), (11.69, -6.75, 7.5)]
slot = s3d.box("Vent slot", VENT_SLOT_WIDTH, VENT_SLOT_LENGTH, LENGTH)
s3d.cut(retainer, s3d.at(slot, on=[s3d.Frame(point) for point in SLOT_CENTERS_A]))
slot = s3d.box("Vent slot", VENT_SLOT_WIDTH, VENT_SLOT_LENGTH, LENGTH)
s3d.cut(retainer, s3d.at(slot, on=[s3d.Frame(point) for point in SLOT_CENTERS_B]))
slot = s3d.box("Vent slot", VENT_SLOT_WIDTH, VENT_SLOT_LENGTH, LENGTH)
s3d.cut(retainer, s3d.at(slot, on=[s3d.Frame(point) for point in SLOT_CENTERS_C]))