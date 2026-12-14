import sand3d as s3d

OUTER_SQUARE_SIZE = 40.0
INNER_CUTOUT_SIZE = 24.0
NUT_THICKNESS = 12.0
HEX_FLAT_TO_FLAT = 10.0
HEX_DEPTH = 8.0
EDGE_CHAMFER = 2.0
CLIP_TAB_THICKNESS = 3.0
CLIP_TAB_WIDTH = 6.0
CLIP_TAB_LENGTH = 10.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0
RIB_DEPTH = 3.0

frame = s3d.extrude("Frame", s3d.rect(OUTER_SQUARE_SIZE, OUTER_SQUARE_SIZE), NUT_THICKNESS)
opening = s3d.extrude("Opening cutter", s3d.rect(INNER_CUTOUT_SIZE, INNER_CUTOUT_SIZE), NUT_THICKNESS)
s3d.cut(frame, opening)
tab = s3d.at(s3d.box("Clip tab", CLIP_TAB_WIDTH, CLIP_TAB_THICKNESS, CLIP_TAB_LENGTH), x=0, y=OUTER_SQUARE_SIZE / 2 + CLIP_TAB_THICKNESS / 2, z=(NUT_THICKNESS - CLIP_TAB_LENGTH) / 2)
s3d.join(frame, tab)
s3d.chamfer(frame, EDGE_CHAMFER, edges="top")
s3d.pocket(frame, s3d.rect(RIB_WIDTH, RIB_HEIGHT), depth=RIB_DEPTH, on=frame.face("+X").move(y=NUT_THICKNESS / 2))
s3d.transform(frame, y=-1.5)