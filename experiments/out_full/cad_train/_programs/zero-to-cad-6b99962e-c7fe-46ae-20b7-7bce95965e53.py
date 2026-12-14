import sand3d as s3d
import math

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 40.0
PLATE_THICKNESS = 5.0
MOUNT_TAB_WIDTH = 10.0
MOUNT_TAB_HEIGHT = 20.0
MOUNT_TAB_THICKNESS = 4.0
POCKET_RADIUS = 12.0
POCKET_DEPTH = 15.0
CLEARANCE_HOLE_DIA = 8.0
MOUNT_HOLE_DIA = 4.5
MOUNT_HOLE_HEAD_DIA = 8.5
MOUNT_HOLE_HEAD_ANGLE = 90
CHAMFER_SIZE = 0.8

mount_tab_x = PLATE_WIDTH / 2 + MOUNT_TAB_WIDTH / 2
mount_hole_y = MOUNT_TAB_HEIGHT / 3
counterbore_depth = (MOUNT_HOLE_HEAD_DIA / 2 - MOUNT_HOLE_DIA / 2) / math.tan(math.radians(MOUNT_HOLE_HEAD_ANGLE / 2))
cutter_extra_depth = PLATE_THICKNESS + MOUNT_TAB_THICKNESS + POCKET_DEPTH

plate = s3d.box("plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")
tabs = s3d.at(s3d.box("tabs", MOUNT_TAB_WIDTH, MOUNT_TAB_HEIGHT, MOUNT_TAB_THICKNESS), z=PLATE_THICKNESS / 2)
s3d.chamfer(tabs, CHAMFER_SIZE, edges="top")
tabs = s3d.at(tabs, on=s3d.ring(2, mount_tab_x, angle=180))
s3d.join(plate, tabs)
s3d.pocket(plate, s3d.circle(POCKET_RADIUS * 2), depth=PLATE_THICKNESS / 2, on=plate.face("bottom"))
s3d.hole(plate, CLEARANCE_HOLE_DIA, on=(0, 0))
s3d.hole(plate, MOUNT_HOLE_DIA, csk=(MOUNT_HOLE_HEAD_DIA, MOUNT_HOLE_HEAD_ANGLE), on=s3d.grid(2, 2, 2 * mount_tab_x, 2 * mount_hole_y).move(z=PLATE_THICKNESS / 2 + MOUNT_TAB_THICKNESS))