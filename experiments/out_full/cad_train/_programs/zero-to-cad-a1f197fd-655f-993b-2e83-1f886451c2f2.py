import sand3d as s3d

OUTER_DIA = 70.0
INNER_DIA = 30.0
COLLAR_LEN = 20.0
SPLIT_WIDTH = 5.0
SPLIT_DEPTH = (OUTER_DIA - INNER_DIA) / 2 - 2.0
LOCK_TAB_LEN = 10.0
LOCK_TAB_THICK = 4.0
DRILL_HOLE_DIA = 6.0
CHAMFER_DIST = 0.5
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_COUNT = 4
HOLE_RADIUS = OUTER_DIA / 2 - 10.0
CLEARANCE = 2.0

collar = s3d.cylinder("collar", OUTER_DIA, COLLAR_LEN)
collar = s3d.cut(collar, s3d.cylinder("bore_tool", INNER_DIA, COLLAR_LEN + 2 * CLEARANCE))
slot = s3d.box("split_slot", SPLIT_WIDTH, SPLIT_DEPTH, COLLAR_LEN + 2 * CLEARANCE)
slot = s3d.at(slot, x=OUTER_DIA / 2 - SPLIT_WIDTH / 2, y=COLLAR_LEN / 2, z=-CLEARANCE)
collar = s3d.cut(collar, slot)
tab = s3d.box("lock_tab", LOCK_TAB_THICK, LOCK_TAB_LEN, COLLAR_LEN)
tab = s3d.at(tab, x=OUTER_DIA / 2 - SPLIT_WIDTH - LOCK_TAB_THICK / 2, y=COLLAR_LEN / 2)
collar = s3d.join(collar, tab)
s3d.hole(collar, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_COUNT, HOLE_RADIUS), depth=COLLAR_LEN)
s3d.chamfer(collar, CHAMFER_DIST, edges="top")