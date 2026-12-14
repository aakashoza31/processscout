import sand3d as s3d
OUTER_RADIUS = 27.0
WALL_THICKNESS = 2.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
BODY_HEIGHT = 22.0
BOTTOM_THICKNESS = 2.0
HUB_RADIUS = 3.97
HUB_HEIGHT = 14.0
HUB_HOLE_RADIUS = 3.0
SPOKE_WIDTH = 5.0
SPOKE_END_RADIUS = 20.33
RIB_HEIGHT = 1.5875
BEVEL_RADIUS = 0.35
body = s3d.cylinder("body", 2 * OUTER_RADIUS, BODY_HEIGHT)
cavity = s3d.at(s3d.cylinder("cavity", 2 * INNER_RADIUS, BODY_HEIGHT - BOTTOM_THICKNESS), z=BOTTOM_THICKNESS)
s3d.cut(body, cavity)
s3d.soften(body, BEVEL_RADIUS, angle=30)
hub = s3d.at(s3d.cylinder("hub", 2 * HUB_RADIUS, HUB_HEIGHT), z=BOTTOM_THICKNESS)
s3d.join(body, hub)
rib_x = s3d.at(s3d.box("horizontal_rib", 2 * SPOKE_END_RADIUS, SPOKE_WIDTH, RIB_HEIGHT), z=BOTTOM_THICKNESS)
rib_y = s3d.at(s3d.box("vertical_rib", SPOKE_WIDTH, 2 * SPOKE_END_RADIUS, RIB_HEIGHT), z=BOTTOM_THICKNESS)
s3d.join(body, rib_x, rib_y)
tips = s3d.at(s3d.cylinder("rib_tip", SPOKE_WIDTH, RIB_HEIGHT), on=s3d.ring(4, SPOKE_END_RADIUS - SPOKE_WIDTH / 2), z=BOTTOM_THICKNESS)
s3d.join(body, tips)
s3d.hole(body, 2 * HUB_HOLE_RADIUS)
