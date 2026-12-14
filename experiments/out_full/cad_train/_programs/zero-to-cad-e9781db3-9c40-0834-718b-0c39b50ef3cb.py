import sand3d as s3d

FRAME_WIDTH = 80.0
FRAME_HEIGHT = 40.0
FRAME_DEPTH = 30.0
WEB_THICKNESS = 5.0
RIB_WIDTH = 12.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 20.0
POCKET_DEPTH = 15.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
NUM_HOLES = 4
CHAMFER_SIZE = 1.0

frame = s3d.extrude("frame", s3d.rect(WEB_THICKNESS, FRAME_HEIGHT), FRAME_DEPTH)
right_web = s3d.at(s3d.extrude("right web", s3d.rect(WEB_THICKNESS, FRAME_HEIGHT), FRAME_DEPTH), x=FRAME_WIDTH / 2 - WEB_THICKNESS / 2)
top = s3d.at(s3d.extrude("top flange", s3d.rect(FRAME_WIDTH, WEB_THICKNESS), FRAME_DEPTH), y=FRAME_HEIGHT / 2 - WEB_THICKNESS / 2)
bottom = s3d.at(s3d.extrude("bottom flange", s3d.rect(FRAME_WIDTH, WEB_THICKNESS), FRAME_DEPTH), y=-(FRAME_HEIGHT / 2 - WEB_THICKNESS / 2))
rib = s3d.extrude("central rib", s3d.rect(RIB_WIDTH, FRAME_HEIGHT - 2 * WEB_THICKNESS), FRAME_DEPTH)
s3d.join(frame, right_web, top, bottom, rib)
s3d.pocket(frame, s3d.rect(POCKET_HEIGHT, POCKET_WIDTH), depth=POCKET_DEPTH, on=s3d.Frame((FRAME_WIDTH / 2, 0, FRAME_DEPTH / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.chamfer(frame, CHAMFER_SIZE, angle=1.0)
