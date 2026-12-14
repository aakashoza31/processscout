import sand3d as s3d

PLATE_WIDTH = 100.0
PLATE_HEIGHT = 80.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 5.0
CAVITY_DIAMETER = 50.0
CAVITY_DEPTH = 3.0
VENT_SLOT_WIDTH = 8.0
VENT_SLOT_HEIGHT = 2.0
VENT_SPACING_X = 12.0
VENT_SPACING_Y = 12.0
VENT_ROWS = 3
VENT_COLS = 4
CHAMFER_SIZE = 0.8
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
RIB_SPACING = 20.0

plate = s3d.at(s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS), z=RIB_HEIGHT)
s3d.pocket(plate, s3d.circle(CAVITY_DIAMETER), depth=CAVITY_DEPTH, on=plate.face("bottom"))
s3d.pocket(plate, s3d.slot(VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT), on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING_X, VENT_SPACING_Y).move(z=RIB_HEIGHT + PLATE_THICKNESS))

rib_y = -PLATE_HEIGHT / 2 + RIB_HEIGHT / 2 + 5
rib_x = PLATE_WIDTH / 2 - RIB_THICKNESS / 2 - 5
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_THICKNESS, RIB_HEIGHT), RIB_HEIGHT), on=s3d.grid(3, 1, rib_x).move(y=rib_y))
s3d.join(plate, ribs)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")