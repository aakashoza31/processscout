import sand3d as s3d
OUTER_RADIUS = 18.5
RING_INNER_RADIUS = 15.23
HUB_RADIUS = 7.5
BORE_RADIUS = 4.75
BODY_HEIGHT = 50.0
HUB_HEIGHT = 53.0
SPOKE_WIDTH = 3.5
SPOKE_COUNT = 4
SPOKE_LENGTH = RING_INNER_RADIUS - HUB_RADIUS + 2.0
SPOKE_CENTER_RADIUS = (HUB_RADIUS + RING_INNER_RADIUS) / 2.0

body = s3d.tube("ParametricRadialBody", OUTER_RADIUS * 2, RING_INNER_RADIUS * 2, BODY_HEIGHT)
body = s3d.at(body, z=(HUB_HEIGHT - BODY_HEIGHT) / 2)
hub = s3d.tube("CentralBoss", HUB_RADIUS * 2, BORE_RADIUS * 2, HUB_HEIGHT)
body = s3d.join(body, hub)
web = s3d.box("RadialWeb", SPOKE_LENGTH, SPOKE_WIDTH, BODY_HEIGHT)
web = s3d.at(web, z=(HUB_HEIGHT - BODY_HEIGHT) / 2)
webs = s3d.at(web, on=s3d.ring(SPOKE_COUNT, SPOKE_CENTER_RADIUS))
body = s3d.join(body, webs)