import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
FILLET_EDGE = 2.0
FILLET_BOTTOM = 1.0
FRAME_OUTER = 50.0
FRAME_INNER = 38.0
FRAME_HEIGHT = 10.0
RIB_WIDTH = 5.0
RIB_DEPTH = 3.0
SCREW_HOLE_DIAMETER = 4.0
SCREW_CHAMFER = 0.3

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS)
s3d.fillet(base, FILLET_EDGE, edges="all")
rib = s3d.at(s3d.box("rib", RIB_WIDTH, BASE_WIDTH - 2 * RIB_WIDTH, RIB_DEPTH), z=BASE_THICKNESS - RIB_DEPTH)
s3d.join(base, rib)
frame = s3d.at(s3d.extrude("frame", s3d.rect(FRAME_OUTER, FRAME_OUTER), FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, frame)
opening = s3d.extrude("opening", s3d.rect(FRAME_INNER, FRAME_INNER), FRAME_HEIGHT + RIB_DEPTH + BASE_THICKNESS, on=s3d.Frame((0, 0, BASE_THICKNESS)))
s3d.cut(base, opening)
s3d.hole(base, SCREW_HOLE_DIAMETER, depth=BASE_THICKNESS + FRAME_HEIGHT + RIB_DEPTH, on=[(20, 20), (20, -20), (-20, 20), (-20, -20)])