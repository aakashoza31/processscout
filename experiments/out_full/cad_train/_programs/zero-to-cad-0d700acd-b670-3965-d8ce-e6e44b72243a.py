import sand3d as s3d
import math

FRAME_WIDTH = 80.0
FRAME_HEIGHT = 60.0
FRAME_DEPTH = 12.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 30.0
POCKET_WIDTH = 66.0
POCKET_HEIGHT = 46.0
POCKET_DEPTH = 8.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 20.0
EDGE_CHAMFER = 0.8
MOUNT_SPACING = 60.0
BOLT_HOLE_DIA = 4.5
BOLT_HEAD_DIA = 9.0
BOLT_HEAD_ANGLE = 90.0

plate = s3d.box("Fire alarm bracket", FRAME_WIDTH, FRAME_HEIGHT, FRAME_DEPTH)
tab = s3d.at(s3d.box("Mounting tab", TAB_WIDTH, TAB_HEIGHT, FRAME_DEPTH), x=-(FRAME_WIDTH + TAB_WIDTH) / 2)
s3d.join(plate, tab)
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=plate.face("top"))
s3d.hole(plate, SLOT_WIDTH, on=s3d.grid(2, 2, FRAME_WIDTH / 2, FRAME_HEIGHT / 2))
