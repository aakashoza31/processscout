import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
FRAME_OUTER = 70.0
FRAME_INNER = 50.0
FRAME_HEIGHT = 10.0
INNER_FILLET = 2.0
OUTER_CHAMFER = 1.0
HOLE_DIAMETER = 3.0
SLOT_WIDTH = 20.0
SLOT_LENGTH = 60.0
SLOT_DEPTH = 2.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=INNER_FILLET), BASE_THICKNESS)
s3d.pocket(base, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=SLOT_DEPTH, on=base.face("top"))
frame = s3d.at(s3d.box("frame", FRAME_OUTER, FRAME_OUTER, FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.chamfer(frame, OUTER_CHAMFER, angle=45)
s3d.join(base, frame)
opening = s3d.at(s3d.extrude("opening", s3d.rect(FRAME_INNER, FRAME_INNER, r=INNER_FILLET), FRAME_HEIGHT + BASE_THICKNESS), z=BASE_THICKNESS)
s3d.cut(base, opening)
s3d.hole(base, HOLE_DIAMETER, on=[(-FRAME_INNER / 2, -FRAME_INNER / 2), (-FRAME_INNER / 2, FRAME_INNER / 2), (FRAME_INNER / 2, -FRAME_INNER / 2), (FRAME_INNER / 2, FRAME_INNER / 2), (0, 0)])