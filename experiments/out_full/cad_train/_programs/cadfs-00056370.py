import sand3d as s3d

BODY_WIDTH = 158.75
BODY_LENGTH = 508.0
BODY_DEPTH = 158.75
TOP_ROUND_RADIUS = 78.74
BOTTOM_CHAMFER = 50.8
END_EDGE_ROUND = 79.248
TAB_WIDTH = 31.75
TAB_LENGTH = 114.3
TAB_PROJECTION = 25.4
SIDE_TAB_WIDTH = 38.1
SIDE_TAB_PROJECTION = 25.4

body = s3d.at(s3d.box("Main body", BODY_WIDTH, BODY_LENGTH, BODY_DEPTH), x=12.7)
s3d.fillet(body, TOP_ROUND_RADIUS, edges="all")
top_tab = s3d.at(s3d.box("End tab", TAB_WIDTH, TAB_LENGTH, TAB_PROJECTION), x=12.7, z=BODY_DEPTH)
bottom_tab = s3d.at(s3d.box("End tab", TAB_WIDTH, TAB_LENGTH, TAB_PROJECTION), x=12.7, z=-TAB_PROJECTION)
side_tab = s3d.at(s3d.box("Side tab", SIDE_TAB_PROJECTION, TAB_LENGTH, SIDE_TAB_WIDTH), x=-79.375, z=(BODY_DEPTH-SIDE_TAB_WIDTH)/2)
s3d.join(body, top_tab, bottom_tab, side_tab)