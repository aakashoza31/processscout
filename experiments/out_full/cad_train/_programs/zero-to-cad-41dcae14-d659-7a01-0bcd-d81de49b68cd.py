import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_HEIGHT = 12.0
CABLE_NOTCH_WIDTH = 10.0
CABLE_NOTCH_DEPTH = 4.0
CABLE_NOTCH_HEIGHT = 6.0
CHAMFER_DISTANCE = 0.8
RIDGE_LENGTH = 60.0
RIDGE_HEIGHT = 8.0
RIDGE_THICKNESS = 2.0
VENT_SLOT_WIDTH = 4.0
VENT_SLOT_HEIGHT = 10.0
VENT_SLOT_DEPTH = 2.0
VENT_SPACING_X = 8.0
VENT_SPACING_Y = 12.0
VENT_COLS = 6
VENT_ROWS = 3
RIB_WIDTH = 6.0
RIB_HEIGHT = 2.5
RIB_DEPTH = 1.5

base = s3d.at(s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_HEIGHT), y=-1.0)
s3d.cut(base, s3d.at(s3d.box("notch cutter", CABLE_NOTCH_WIDTH, CABLE_NOTCH_DEPTH, CABLE_NOTCH_HEIGHT), y=-1.0))
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")
ridge = s3d.at(s3d.box("snap-fit ridge", RIDGE_LENGTH, RIDGE_THICKNESS, RIDGE_HEIGHT), y=25.0, z=2.0)
s3d.join(base, ridge)
vents = s3d.at(s3d.extrude("vent cutter", s3d.rect(VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT), VENT_SLOT_DEPTH), on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING_X, VENT_SPACING_Y).move(y=-1.0), z=BASE_HEIGHT - VENT_SLOT_DEPTH)
s3d.cut(base, vents)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), on=[s3d.Frame((-BASE_LENGTH / 2 + RIB_WIDTH / 2, -1.0, BASE_HEIGHT)), s3d.Frame((BASE_LENGTH / 2 - RIB_WIDTH / 2, -1.0, BASE_HEIGHT)), s3d.Frame((0, -BASE_WIDTH / 2 + RIB_WIDTH / 2 - 1.0, BASE_HEIGHT)), s3d.Frame((0, BASE_WIDTH / 2 - RIB_WIDTH / 2 - 1.0, BASE_HEIGHT))])
s3d.join(base, ribs)