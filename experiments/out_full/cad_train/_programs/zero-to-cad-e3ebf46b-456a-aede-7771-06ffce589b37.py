import sand3d as s3d
import math
OUTER_DIAMETER = 60.0
INNER_DIAMETER = 30.0
SPACER_HEIGHT = 12.0
RIB_HEIGHT = 3.0
RIB_RADIAL_WIDTH = 5.0
FILLET_RADIUS = 1.0
CHAMFER_DEPTH = 0.5
HOLE_DIAMETER = 5.0
MOUNT_TAB_WIDTH = 8.0
MOUNT_TAB_HEIGHT = 3.0
MOUNT_TAB_THICKNESS = 2.0
MOUNT_TAB_COUNT = 4
body = s3d.revolve("Spacer", [(15.5, 0), (29.5, 0), (30, 0.5), (30, 11), s3d.arc(center=(29, 11), r=1, start=0, end=90), (21, 12), s3d.arc(center=(20, 11), r=1, start=90, end=0), (20, 9), (15, 9), (15, 0.5)])
tabs = s3d.at(s3d.box("MountTabs", MOUNT_TAB_WIDTH, MOUNT_TAB_THICKNESS, MOUNT_TAB_HEIGHT), on=s3d.ring(MOUNT_TAB_COUNT, 31))
s3d.join(body, tabs)