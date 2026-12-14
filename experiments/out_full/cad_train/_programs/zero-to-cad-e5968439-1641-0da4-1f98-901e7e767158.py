import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 8.0
TAB_LENGTH = 30.0
TAB_WIDTH = 30.0
TAB_HEIGHT = 5.0
HOLE_DIAMETER = 6.5
HOLE_PITCH_X = 40.0
HOLE_PITCH_Y = 30.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 6.0
RIB_LENGTH = BASE_LENGTH - 20.0
RIB_HEIGHT = 2.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=FILLET_RADIUS), BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")
tab = s3d.at(s3d.box("tab", TAB_LENGTH, TAB_WIDTH, TAB_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, tab)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(3, 2, HOLE_PITCH_X, HOLE_PITCH_Y))
rib_x = s3d.box("rib_x", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT)
rib_y = s3d.at(s3d.box("rib_y", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), rz=90)
s3d.join(base, rib_x, rib_y)