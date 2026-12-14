import sand3d as s3d
WIDTH = 20
HEIGHT = 60
LENGTH = 50
EDGE_OFFSET = 1.5
WEB_BOTTOM = 17.5
WEB_TOP = 42.5
WEB_WIDTH = WIDTH - 2 * EDGE_OFFSET
RAIL_DEPTH = 3
SIDE_RAIL_WIDTH = 4
CHANNEL_WIDTH = 1
BEVEL_RADIUS = 0.45
LIP_HEIGHT = 1.5
web = s3d.box("central_web", WEB_WIDTH, WEB_TOP - WEB_BOTTOM, LENGTH)
s3d.at(web, y=(WEB_BOTTOM + WEB_TOP) / 2 - HEIGHT / 2)
low_cap = s3d.box("lower_cap", WEB_WIDTH, RAIL_DEPTH, LENGTH)
s3d.at(low_cap, y=RAIL_DEPTH / 2 - HEIGHT / 2)
high_cap = s3d.box("upper_cap", WEB_WIDTH, RAIL_DEPTH, LENGTH)
s3d.at(high_cap, y=HEIGHT - RAIL_DEPTH / 2 - HEIGHT / 2)
left = s3d.box("left_side", SIDE_RAIL_WIDTH, WEB_TOP - EDGE_OFFSET, LENGTH)
s3d.at(left, x=SIDE_RAIL_WIDTH / 2 - WIDTH / 2, y=(EDGE_OFFSET + WEB_TOP) / 2 - HEIGHT / 2)
right = s3d.box("right_side", SIDE_RAIL_WIDTH, WEB_TOP - EDGE_OFFSET, LENGTH)
s3d.at(right, x=WIDTH - SIDE_RAIL_WIDTH / 2 - WIDTH / 2, y=(EDGE_OFFSET + WEB_TOP) / 2 - HEIGHT / 2)
low_lip = s3d.box("lower_lip", WEB_WIDTH, LIP_HEIGHT, LENGTH)
s3d.at(low_lip, y=WEB_BOTTOM - LIP_HEIGHT / 2 - HEIGHT / 2)
high_lip = s3d.box("upper_lip", WEB_WIDTH, LIP_HEIGHT, LENGTH)
s3d.at(high_lip, y=WEB_TOP + LIP_HEIGHT / 2 - HEIGHT / 2)
wall_a = s3d.box("channel_wall_a", CHANNEL_WIDTH, 13, LENGTH)
s3d.at(wall_a, x=4 + CHANNEL_WIDTH / 2 - WIDTH / 2, y=EDGE_OFFSET + 6.5 - HEIGHT / 2)
wall_b = s3d.box("channel_wall_b", CHANNEL_WIDTH, 13, LENGTH)
s3d.at(wall_b, x=WIDTH - 4 - CHANNEL_WIDTH / 2 - WIDTH / 2, y=EDGE_OFFSET + 6.5 - HEIGHT / 2)
wall_c = s3d.box("channel_wall_c", CHANNEL_WIDTH, 13, LENGTH)
s3d.at(wall_c, x=4 + CHANNEL_WIDTH / 2 - WIDTH / 2, y=HEIGHT - EDGE_OFFSET - 6.5 - HEIGHT / 2)
wall_d = s3d.box("channel_wall_d", CHANNEL_WIDTH, 13, LENGTH)
s3d.at(wall_d, x=WIDTH - 4 - CHANNEL_WIDTH / 2 - WIDTH / 2, y=HEIGHT - EDGE_OFFSET - 6.5 - HEIGHT / 2)
rib_a = s3d.box("web_rib_a", CHANNEL_WIDTH, WEB_TOP - WEB_BOTTOM, LENGTH)
s3d.at(rib_a, x=SIDE_RAIL_WIDTH - CHANNEL_WIDTH / 2 - WIDTH / 2, y=(WEB_BOTTOM + WEB_TOP) / 2 - HEIGHT / 2)
rib_b = s3d.box("web_rib_b", CHANNEL_WIDTH, WEB_TOP - WEB_BOTTOM, LENGTH)
s3d.at(rib_b, x=WIDTH - SIDE_RAIL_WIDTH + CHANNEL_WIDTH / 2 - WIDTH / 2, y=(WEB_BOTTOM + WEB_TOP) / 2 - HEIGHT / 2)
s3d.join(web, low_cap, high_cap, left, right, low_lip, high_lip, wall_a, wall_b, wall_c, wall_d, rib_a, rib_b)
s3d.chamfer(web, BEVEL_RADIUS, edges="all")