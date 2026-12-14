import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_HEIGHT = 12.0
FRAME_THICKNESS = 4.0
HEX_RADIUS = 30.0
OUTER_DIAMETER = 2 * HEX_RADIUS
INNER_DIAMETER = OUTER_DIAMETER - 2 * FRAME_THICKNESS
CHAMFER_SIZE = 0.8
HOLE_DIAMETER = 5.5
COUNTERBORE_DIAMETER = 9.0
COUNTERBORE_DEPTH = 3.0
RECT_WIDTH = 30.0
RECT_HEIGHT = 20.0

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="side", angle=45)
s3d.pocket(base, s3d.rect(RECT_WIDTH, RECT_HEIGHT), depth=BASE_THICKNESS)
frame = s3d.extrude("Hexagonal frame", s3d.polygon(6, OUTER_DIAMETER), FRAME_HEIGHT, on=base.face("top"))
s3d.pocket(frame, s3d.polygon(6, INNER_DIAMETER), depth=FRAME_HEIGHT)
s3d.join(base, frame)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(6, HEX_RADIUS), cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
s3d.chamfer(base, CHAMFER_SIZE / 2, edges="bottom")