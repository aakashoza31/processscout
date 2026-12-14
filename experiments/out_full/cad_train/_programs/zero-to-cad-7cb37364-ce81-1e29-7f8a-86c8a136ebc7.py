import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_OUTER = 50.0
FRAME_INNER = 40.0
FRAME_HEIGHT = 8.0
HOLE_DIAMETER = 6.0
NUM_HOLES = 6
HOLE_SPACING = 12.0
CHAMFER_EDGE = 1.0
CHAMFER_TOP = 0.8
BOTTOM_FILLET = 0.5

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_EDGE), BASE_THICKNESS)
s3d.chamfer(base, BOTTOM_FILLET, edges="bottom")
frame = s3d.extrude("frame", s3d.rect(FRAME_OUTER, FRAME_OUTER), FRAME_HEIGHT, on=base.face("top"))
s3d.pocket(frame, s3d.rect(FRAME_INNER, FRAME_INNER), depth=FRAME_HEIGHT)
s3d.chamfer(frame, CHAMFER_TOP, edges="top")
s3d.join(base, frame)
s3d.pocket(base, s3d.rect(BASE_LENGTH - 20, BASE_WIDTH - 20), depth=3.5, on=base.face("bottom"))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING))