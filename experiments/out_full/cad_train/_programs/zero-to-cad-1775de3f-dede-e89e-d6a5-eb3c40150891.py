import sand3d as s3d

BAR_LENGTH = 80.0
BAR_WIDTH = 30.0
BAR_HEIGHT = 15.0
POCKET_RADIUS = 6.0
POCKET_DEPTH = 8.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 60.0
HOLE_OFFSET = 10.0
KEYWAY_WIDTH = 4.0
KEYWAY_HEIGHT = 8.0
KEYWAY_DEPTH = BAR_WIDTH - 2.0

bar = s3d.box("Bar", BAR_WIDTH, BAR_HEIGHT, BAR_LENGTH)
s3d.fillet(bar, FILLET_RADIUS, edges="side")
pocket_center_z = BAR_LENGTH / 2 + (BAR_HEIGHT / 2 - POCKET_RADIUS - 2.0)
pocket_tool = s3d.cylinder("pocket cutter", POCKET_RADIUS * 2, POCKET_DEPTH)
pocket_tool = s3d.at(pocket_tool, x=BAR_WIDTH / 2 - POCKET_DEPTH, z=pocket_center_z, ry=90)
s3d.cut(bar, pocket_tool)
entrance = s3d.cone("pocket entrance", POCKET_RADIUS * 2, CHAMFER_DIST, d2=(POCKET_RADIUS + CHAMFER_DIST) * 2)
entrance = s3d.at(entrance, x=BAR_WIDTH / 2 - CHAMFER_DIST, z=pocket_center_z, ry=90)
s3d.cut(bar, entrance)
keyway = s3d.box("keyway cutter", KEYWAY_WIDTH, KEYWAY_HEIGHT, KEYWAY_DEPTH + 2.0)
keyway = s3d.at(keyway, y=HOLE_OFFSET, z=BAR_LENGTH - KEYWAY_DEPTH / 2)
s3d.cut(bar, keyway)