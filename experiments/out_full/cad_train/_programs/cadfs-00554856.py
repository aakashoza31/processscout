import sand3d as s3d

EXTRUSION_DEPTH = 25.4
EXTRUSION_OFFSET = 25.4
HUB_OUTER_RADIUS = 12.72
HUB_INNER_RADIUS = 6.35
BLADE_COUNT = 8
WEB_WIDTH = 2.54
PADDLE_WIDTH = 15.24
PADDLE_LENGTH = 25.4
WEB_INNER_RADIUS = 12.6
WEB_OUTER_RADIUS = 38.2
PADDLE_INNER_RADIUS = 37.9

hub = s3d.extrude("Hub", s3d.circle(HUB_OUTER_RADIUS * 2), EXTRUSION_DEPTH)
s3d.hole(hub, HUB_INNER_RADIUS * 2)
webs = s3d.extrude("Web", s3d.rect(WEB_OUTER_RADIUS - WEB_INNER_RADIUS, WEB_WIDTH), EXTRUSION_DEPTH)
s3d.at(webs, x=(WEB_INNER_RADIUS + WEB_OUTER_RADIUS) / 2)
webs = s3d.at(webs, on=s3d.ring(BLADE_COUNT, 0))
paddles = s3d.extrude("Paddle", s3d.rect(PADDLE_LENGTH, PADDLE_WIDTH), EXTRUSION_DEPTH)
s3d.at(paddles, x=PADDLE_INNER_RADIUS + PADDLE_LENGTH / 2)
paddles = s3d.at(paddles, on=s3d.ring(BLADE_COUNT, 0))
s3d.join(hub, webs, paddles)
