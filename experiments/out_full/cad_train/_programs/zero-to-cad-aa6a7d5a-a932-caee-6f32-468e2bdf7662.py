import sand3d as s3d

BASE_DIAMETER = 80.0
BASE_THICKNESS = 12.0
CAVITY_DIAMETER = 40.0
CAVITY_DEPTH = 4.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 8.0
HOLE_SPACING = 30.0
HOLE_ROWS = 2
HOLE_COLUMNS = 2
TAB_WIDTH = 20.0
TAB_HEIGHT = 30.0
TAB_THICKNESS = 8.0

bracket = s3d.cylinder("Bracket", BASE_DIAMETER, BASE_THICKNESS)
tab = s3d.at(s3d.box("MountingTab", TAB_WIDTH, TAB_THICKNESS, BASE_THICKNESS), x=BASE_DIAMETER / 2 - TAB_WIDTH / 2)
s3d.join(bracket, tab)
s3d.pocket(bracket, s3d.circle(CAVITY_DIAMETER), depth=CAVITY_DEPTH, on=bracket.face("bottom"))
s3d.fillet(bracket, FILLET_RADIUS, edges="top")
s3d.hole(bracket, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING).move(z=BASE_THICKNESS))