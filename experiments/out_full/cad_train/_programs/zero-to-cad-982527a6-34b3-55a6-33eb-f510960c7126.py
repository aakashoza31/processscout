import sand3d as s3d
import math

DISC_RADIUS = 30
DISC_THICKNESS = 5
TAB_WIDTH = 15
TAB_HEIGHT = 5
SLOT_WIDTH = 8
SLOT_LENGTH = 56
MOUNT_HOLE_DIAMETER = 3
FILLET_RADIUS = 1
CHAMFER_DISTANCE = 0.5
POCKET_RADIUS = 5
POCKET_DEPTH = 2
TAB_OVERLAP = 0.1
CUTTER_EXTRA_DEPTH = DISC_THICKNESS + 2
BEVEL_SEGMENTS = 3

disc = s3d.cylinder("Part", DISC_RADIUS * 2, DISC_THICKNESS)
tab_center_x = DISC_RADIUS + TAB_WIDTH / 2
tab = s3d.at(s3d.box("Tab", TAB_WIDTH + TAB_OVERLAP, TAB_HEIGHT, DISC_THICKNESS), x=tab_center_x - TAB_OVERLAP / 2)
s3d.join(disc, tab)
s3d.hole(disc, POCKET_RADIUS * 2, depth=POCKET_DEPTH, on=disc.face("top"))
s3d.pocket(disc, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=None, on=disc.face("top"))
s3d.hole(disc, MOUNT_HOLE_DIAMETER, on=(tab_center_x, 0))
s3d.chamfer(disc, CHAMFER_DISTANCE, angle=30)