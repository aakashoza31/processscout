import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_HEIGHT = 25.0
TAB_LENGTH = 30.0
TAB_WIDTH = 10.0
OPENING_SIDE = 42.5
OPENING_FLOOR = 5.0
MOUNT_OFFSET = 15.5
MOUNT_DIAMETER = 3.2
CENTER_HOLE_DIAMETER = 12.0
SIDE_HOLE_DIAMETER = 4.2
EDGE_ROUND = 5.0

body = s3d.box("main_plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_HEIGHT)
tabs = s3d.box("tab", TAB_LENGTH, TAB_WIDTH, PLATE_HEIGHT)
tabs = s3d.at(tabs, x=PLATE_LENGTH / 2 + TAB_LENGTH / 2, y=-PLATE_WIDTH / 2 + TAB_WIDTH / 2)
other_tab = s3d.transform(s3d.copy(tabs), mirror="x")
s3d.join(body, tabs, other_tab)
recess = s3d.at(s3d.box("central_recess", OPENING_SIDE, OPENING_SIDE, PLATE_HEIGHT - OPENING_FLOOR + 0.2), z=OPENING_FLOOR)
s3d.cut(body, recess)
s3d.hole(body, MOUNT_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_OFFSET, 2 * MOUNT_OFFSET))
s3d.hole(body, CENTER_HOLE_DIAMETER, depth=OPENING_FLOOR + 1, on=(0, 0))
tab_holes = s3d.cylinder("tab_holes", SIDE_HOLE_DIAMETER, TAB_LENGTH + 2)
tab_holes = s3d.at(tab_holes, x=PLATE_LENGTH / 2 + TAB_LENGTH / 2, y=-PLATE_WIDTH / 2 + TAB_WIDTH / 2, z=PLATE_HEIGHT / 2, ry=90)
s3d.cut(body, tab_holes, s3d.transform(s3d.copy(tab_holes), mirror="x"))
s3d.chamfer(body, EDGE_ROUND, edges="all", angle=35)
