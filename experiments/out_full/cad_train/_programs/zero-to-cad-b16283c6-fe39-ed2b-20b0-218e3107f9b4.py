import sand3d as s3d
BASE_SIZE = 40.0
TOP_SIZE = 30.0
OFFSET_X = 5.0
OFFSET_Y = 5.0
THICKNESS = 12.0
CHAMFER = 1.0
HOLE_DIA = 5.0
HOLE_DEPTH = 8.0
SLOT_WIDTH = 10.0
SLOT_HEIGHT = 6.0
bottom = s3d.at(s3d.rect(BASE_SIZE, BASE_SIZE), z=0)
top = s3d.at(s3d.rect(TOP_SIZE, TOP_SIZE), x=OFFSET_X, y=OFFSET_Y, z=THICKNESS)
body = s3d.loft("LoftedPart", bottom, top)
s3d.chamfer(body, CHAMFER, edges="all")
s3d.hole(body, HOLE_DIA, depth=HOLE_DEPTH, on=body.face("end").move(x=OFFSET_X, y=OFFSET_Y))
slot_frame = s3d.Frame((BASE_SIZE / 2, OFFSET_Y, THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.pocket(body, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=THICKNESS / 2, on=slot_frame)