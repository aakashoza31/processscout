import sand3d as s3d

BASE_WIDTH = 80.0
BASE_HEIGHT = 60.0
BASE_THICKNESS = 8.0
MOUNT_TAB_WIDTH = 10.0
MOUNT_TAB_HEIGHT = 30.0
POCKET_RADIUS = 20.0
POCKET_DEPTH = 6.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 30.0
HOLE_ROWS = 2
HOLE_DEPTH = 6.0

base = s3d.at(s3d.box("Base", BASE_WIDTH, BASE_HEIGHT, BASE_THICKNESS), y=-15, z=0.5)
tabs = s3d.at(s3d.box("tabs", MOUNT_TAB_WIDTH, MOUNT_TAB_HEIGHT, BASE_THICKNESS), on=s3d.grid(2, 1, BASE_WIDTH - MOUNT_TAB_WIDTH), y=30, z=0)
s3d.join(base, tabs)
top = base.face("top")
s3d.hole(base, POCKET_RADIUS * 2, depth=POCKET_DEPTH, on=top.move(y=-15))
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING, on=top.move(y=-15)))
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH + BASE_THICKNESS / 2, on=s3d.grid(2, 2, BASE_WIDTH - MOUNT_TAB_WIDTH, MOUNT_TAB_HEIGHT / 2, on=top.move(y=30)))