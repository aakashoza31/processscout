import sand3d as s3d

BASE_DIAMETER = 80.0
BASE_THICKNESS = 8.0
RIB_RADIUS = 20.0
RIB_HEIGHT = 6.0
OUTER_FILLET_RADIUS = 0.8
RIB_CHAMFER = 0.8
HOLE_DIAMETER = 5.0
HOLE_PITCH = 25.0
HOLE_ROWS = 3
HOLE_COLUMNS = 3
MARGIN = 10.0
TAB_WIDTH = 12.0
TAB_LENGTH = 25.0
TAB_HEIGHT = 4.0

base = s3d.cylinder("base", BASE_DIAMETER, BASE_THICKNESS)
s3d.fillet(base, OUTER_FILLET_RADIUS, edges="all")
tab = s3d.box("tab", TAB_WIDTH, TAB_LENGTH, TAB_HEIGHT)
tab = s3d.at(tab, x=BASE_DIAMETER / 2 - TAB_WIDTH / 2, z=0)
s3d.join(base, tab)
rib = s3d.cylinder("rib", RIB_RADIUS * 2, RIB_HEIGHT)
s3d.chamfer(rib, RIB_CHAMFER, edges="all")
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_PITCH, HOLE_PITCH).move(x=MARGIN + HOLE_PITCH, y=MARGIN + HOLE_PITCH))