import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
BASE_CHAMFER = 1.5
FRAME_OUTER_RADIUS = 25.0
FRAME_INNER_RADIUS = 18.0
FRAME_HEIGHT = 8.0
FRAME_CHAMFER = 0.8
BOLT_HOLE_DIAMETER = 4.0
BOLT_PATTERN_RADIUS = 20.0
BOLT_HOLE_CHAMFER = 0.3
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 3.0
RIB_WIDTH = 5.0
RIB_THICKNESS = 2.0
RIB_SPACING = 20.0

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=BASE_CHAMFER), BASE_THICKNESS)
s3d.pocket(base, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=base.face("top"))
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS), FRAME_HEIGHT), on=s3d.grid(2, 1, RIB_SPACING), z=BASE_THICKNESS)
s3d.join(base, ribs)
frame_outer = s3d.extrude("Frame", s3d.polygon(5, FRAME_OUTER_RADIUS), FRAME_HEIGHT)
frame_inner = s3d.extrude("FrameOpening", s3d.polygon(5, FRAME_INNER_RADIUS), FRAME_HEIGHT)
frame = s3d.cut(frame_outer, frame_inner)
frame = s3d.chamfer(frame, FRAME_CHAMFER, edges="side")
frame = s3d.at(frame, z=BASE_THICKNESS, rz=90)
s3d.join(base, frame)
s3d.hole(base, BOLT_HOLE_DIAMETER, on=s3d.ring(5, BOLT_PATTERN_RADIUS))