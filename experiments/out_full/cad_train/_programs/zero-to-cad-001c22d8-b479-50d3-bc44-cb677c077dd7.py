import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 60.0
BASE_THICKNESS = 5.0
FRAME_THICK = 5.0
FRAME_HEIGHT = 10.0
RIB_WIDTH = 2.0
RIB_HEIGHT = 5.0
SCREW_HOLE_DIA = 4.0
HOLE_PITCH_X = 30.0
HOLE_OFFSET_Y = 12.0
CHAMFER_SIZE = 0.5

INNER_WIDTH = BASE_WIDTH - 2 * FRAME_THICK
INNER_DEPTH = BASE_DEPTH - 2 * FRAME_THICK

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_DEPTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
left = s3d.at(s3d.box("left frame", FRAME_THICK, BASE_DEPTH, FRAME_HEIGHT), x=-(BASE_WIDTH / 2 - FRAME_THICK / 2), z=BASE_THICKNESS)
right = s3d.at(s3d.box("right frame", FRAME_THICK, BASE_DEPTH, FRAME_HEIGHT), x=BASE_WIDTH / 2 - FRAME_THICK / 2, z=BASE_THICKNESS)
front = s3d.at(s3d.box("front frame", INNER_WIDTH, FRAME_THICK, FRAME_HEIGHT), y=-(BASE_DEPTH / 2 - FRAME_THICK / 2), z=BASE_THICKNESS)
back = s3d.at(s3d.box("back frame", INNER_WIDTH, FRAME_THICK, FRAME_HEIGHT), y=BASE_DEPTH / 2 - FRAME_THICK / 2, z=BASE_THICKNESS)
long_rib = s3d.at(s3d.box("longitudinal rib", RIB_WIDTH, INNER_DEPTH, RIB_HEIGHT), z=BASE_THICKNESS)
trans_rib = s3d.at(s3d.box("transverse rib", INNER_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, left, right, front, back, long_rib, trans_rib)
s3d.hole(base, SCREW_HOLE_DIA, on=s3d.grid(3, 2, HOLE_PITCH_X, 2 * HOLE_OFFSET_Y))