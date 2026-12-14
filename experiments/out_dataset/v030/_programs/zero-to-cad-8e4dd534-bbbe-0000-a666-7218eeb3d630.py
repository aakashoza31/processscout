import sand3d as s3d

PLATE_LEN = 70.0
PLATE_WID = 40.0
PLATE_THICK = 6.0
POCKET_LEN = 30.0
POCKET_WID = 20.0
RIB_HEIGHT = 20.0
RIB_WIDTH = 4.0
RIB_THICK = 2.0
HOLE_DIAM = 4.0
HOLE_PITCH_X = 20.0
HOLE_PITCH_Y = 20.0
HOLE_COLS = 3
HOLE_ROWS = 2
CHAMFER_DIST = 0.5

plate = s3d.at(s3d.box("result", PLATE_LEN, PLATE_WID, PLATE_THICK), z=1.0)
s3d.pocket(plate, s3d.rect(POCKET_LEN, POCKET_WID), depth=PLATE_THICK, on=plate.face("top"))
s3d.chamfer(plate, CHAMFER_DIST, angle=45)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICK, RIB_HEIGHT), rz=45)
rib = s3d.at(rib, on=s3d.grid(2, 2, PLATE_LEN - RIB_WIDTH, PLATE_WID - RIB_THICK), z=0)
s3d.join(plate, rib)
s3d.hole(plate, HOLE_DIAM, depth=RIB_HEIGHT + PLATE_THICK + 2.0, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH_X, HOLE_PITCH_Y).move(z=RIB_HEIGHT + PLATE_THICK / 2))