import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
FRAME_OUTER_WIDTH = 70.0
FRAME_OUTER_HEIGHT = 50.0
FRAME_INNER_WIDTH = 55.0
FRAME_INNER_HEIGHT = 35.0
FRAME_HEIGHT = 8.0
CHAMFER_EDGE = 0.5
HOLE_DIAMETER = 5.0
HOLE_OFFSET_X = 25.0
HOLE_OFFSET_Y = 12.0
RIB_WIDTH = 4.0
RIB_LENGTH = 20.0
RIB_HEIGHT = BASE_THICKNESS

base = s3d.at(s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_EDGE), BASE_THICKNESS), z=RIB_HEIGHT)
frame = s3d.extrude("frame", s3d.ellipse(2 * FRAME_OUTER_WIDTH, 2 * FRAME_OUTER_HEIGHT), FRAME_HEIGHT, on=base.face("top"))
opening = s3d.at(s3d.extrude("opening", s3d.rect(FRAME_INNER_WIDTH, FRAME_INNER_HEIGHT), FRAME_HEIGHT), z=BASE_THICKNESS + RIB_HEIGHT)
s3d.cut(frame, opening)
s3d.join(base, frame)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))
rib = s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(2, 2, BASE_LENGTH - RIB_LENGTH, BASE_WIDTH - RIB_WIDTH))
s3d.join(base, ribs)