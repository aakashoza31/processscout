import sand3d as s3d
OUTER_LEN = 80.0
OUTER_WID = 50.0
OUTER_HT = 20.0
WALL_THK = 2.0
SHELF_INSET = 5.0
SHELF_HT = 3.0
PCB_HOLE_DIA = 2.0
MOUNT_HOLE_OFFSET = 8.0
SNAP_TAB_WIDTH = 4.0
SNAP_TAB_LEN = 10.0
SNAP_TAB_THK = 1.5
CHAMFER_SZ = 0.5
INNER_LEN = OUTER_LEN - 2 * WALL_THK
INNER_WID = OUTER_WID - 2 * WALL_THK
SHELF_LEN = INNER_LEN - 2 * SHELF_INSET
SHELF_WID = INNER_WID - 2 * SHELF_INSET
HX = (SHELF_LEN / 2) - MOUNT_HOLE_OFFSET
HY = (SHELF_WID / 2) - MOUNT_HOLE_OFFSET
body = s3d.box("enclosure", OUTER_LEN, OUTER_WID, OUTER_HT)
cavity = s3d.at(s3d.box("cavity", INNER_LEN, INNER_WID, OUTER_HT), z=WALL_THK)
s3d.cut(body, cavity)
shelf = s3d.at(s3d.box("shelf", SHELF_LEN, SHELF_WID, SHELF_HT), z=WALL_THK - SHELF_HT / 2)
s3d.join(body, shelf)
tabs = s3d.at(s3d.box("tab", SNAP_TAB_LEN, SNAP_TAB_WIDTH, SNAP_TAB_THK), on=[s3d.Frame((0, OUTER_WID / 2, OUTER_HT)), s3d.Frame((0, -OUTER_WID / 2, OUTER_HT)), s3d.Frame((OUTER_LEN / 2, 0, OUTER_HT)), s3d.Frame((-OUTER_LEN / 2, 0, OUTER_HT))])
s3d.join(body, tabs)
s3d.hole(body, PCB_HOLE_DIA, on=s3d.grid(2, 2, 2 * HX, 2 * HY))