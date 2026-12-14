import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_OUTER_LENGTH = 70.0
FRAME_OUTER_WIDTH = 50.0
FRAME_INNER_LENGTH = 60.0
FRAME_INNER_WIDTH = 40.0
FRAME_HEIGHT = 8.0
TAB_LENGTH = 20.0
TAB_WIDTH = 15.0
TAB_THICKNESS = 6.0
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 15.0

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DIST, edges="bottom", angle=45)
frame = s3d.extrude("frame", s3d.rect(FRAME_OUTER_LENGTH, FRAME_OUTER_WIDTH), FRAME_HEIGHT, on=base.face("top"))
opening = s3d.extrude("opening", s3d.rect(FRAME_INNER_LENGTH, FRAME_INNER_WIDTH), FRAME_HEIGHT, on=base.face("top"))
s3d.cut(frame, opening)
s3d.join(base, frame)
tab = s3d.box("tab", TAB_LENGTH, TAB_WIDTH, TAB_THICKNESS)
tab = s3d.at(tab, y=FRAME_OUTER_WIDTH / 2 + TAB_WIDTH / 2, z=BASE_THICKNESS)
s3d.chamfer(tab, CHAMFER_DIST, edges="side", angle=45)
s3d.join(base, tab)
s3d.hole(base, HOLE_DIAMETER, on=[(-HOLE_OFFSET, -HOLE_OFFSET), (HOLE_OFFSET, -HOLE_OFFSET), (-HOLE_OFFSET, HOLE_OFFSET), (HOLE_OFFSET, HOLE_OFFSET), (0, -HOLE_OFFSET), (0, HOLE_OFFSET), (0, 0)])