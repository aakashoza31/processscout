import sand3d as s3d
OUTER_RADIUS = 51.435
BODY_INNER_RADIUS = 47.625
FLANGE_OUTER_RADIUS = 61.976
FLANGE_THICKNESS = 3.175
BODY_HEIGHT = 36.068
HUB_RADIUS = 12.7
HUB_BORE_RADIUS = 10.32
SPOKE_WIDTH = 14.732
SPOKE_HEIGHT = 7.62
SPOKE_COUNT = 3
HUB_HEIGHT = 39.243
body = s3d.tube("body", OUTER_RADIUS * 2, BODY_INNER_RADIUS * 2, BODY_HEIGHT)
flange = s3d.at(s3d.tube("flange", FLANGE_OUTER_RADIUS * 2, BODY_INNER_RADIUS * 2, FLANGE_THICKNESS), z=BODY_HEIGHT)
s3d.join(body, flange)
hub = s3d.tube("hub", HUB_RADIUS * 2, HUB_BORE_RADIUS * 2, HUB_HEIGHT)
s3d.join(body, hub)
spoke_inner_radius = HUB_RADIUS - SPOKE_WIDTH / 2
spoke_outer_radius = BODY_INNER_RADIUS
spoke_length = spoke_outer_radius - spoke_inner_radius
spoke_center_radius = (spoke_inner_radius + spoke_outer_radius) / 2
support = s3d.box("support", spoke_length, SPOKE_WIDTH, SPOKE_HEIGHT)
support = s3d.at(support, z=BODY_HEIGHT / 2 - SPOKE_HEIGHT / 2, on=s3d.ring(SPOKE_COUNT, spoke_center_radius))
s3d.join(body, support)