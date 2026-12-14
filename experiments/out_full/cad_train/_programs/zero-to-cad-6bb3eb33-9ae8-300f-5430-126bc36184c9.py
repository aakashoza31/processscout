import sand3d as s3d

OUTER_RADIUS = 45.0
INNER_RADIUS = 30.0
PLATE_THICKNESS = 5.0
RIM_HEIGHT = 3.0
WELD_TAB_WIDTH = 6.0
WELD_TAB_HEIGHT = 8.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 12.0
CHAMFER_SIZE = 0.5

base = s3d.cylinder("Plate and rim", 2 * OUTER_RADIUS, RIM_HEIGHT)
center_plate = s3d.cylinder("Central plate", 2 * INNER_RADIUS, PLATE_THICKNESS)
s3d.join(base, center_plate)
tab = s3d.box("Weld tab", WELD_TAB_WIDTH, WELD_TAB_HEIGHT, PLATE_THICKNESS)
tabs = s3d.at(tab, on=[s3d.Frame((OUTER_RADIUS - WELD_TAB_WIDTH / 2, 0, 0)), s3d.Frame((0, OUTER_RADIUS - WELD_TAB_WIDTH / 2, 0)), s3d.Frame((-(OUTER_RADIUS - WELD_TAB_WIDTH / 2), 0, 0)), s3d.Frame((0, -(OUTER_RADIUS - WELD_TAB_WIDTH / 2), 0))])
s3d.join(base, tabs)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING).move(y=-2 * HOLE_SPACING))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(5, 1, HOLE_SPACING).move(y=-HOLE_SPACING))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(5, 1, HOLE_SPACING))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(5, 1, HOLE_SPACING).move(y=HOLE_SPACING))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING).move(y=2 * HOLE_SPACING))