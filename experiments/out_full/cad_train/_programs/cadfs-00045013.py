import sand3d as s3d
OUTER_RADIUS = 177.8
BORE_RADIUS = 38.1
HOLE_RADIUS = 22.86
HOLE_CIRCLE_RADIUS = 114.3
HUB_RADIUS = 76.2
CAVITY_RADIUS = 152.4
BODY_HEIGHT = 152.4
CAVITY_FLOOR_HEIGHT = 50.8
SLOT_HALF_WIDTH = 12.7
SLOT_INNER_Y = 25.4
SLOT_OUTER_Y = 50.8
body = s3d.cylinder("Part", 2 * OUTER_RADIUS, BODY_HEIGHT)
s3d.hole(body, 2 * BORE_RADIUS)
slot = s3d.at(s3d.box("Bore slot", 2 * SLOT_HALF_WIDTH, SLOT_OUTER_Y - SLOT_INNER_Y, BODY_HEIGHT), y=(SLOT_INNER_Y + SLOT_OUTER_Y) / 2, z=0)
s3d.cut(body, slot)
s3d.hole(body, 2 * HOLE_RADIUS, on=s3d.ring(3, HOLE_CIRCLE_RADIUS, start=90))
channel = s3d.extrude("Channel", s3d.circle(2 * CAVITY_RADIUS), BODY_HEIGHT - CAVITY_FLOOR_HEIGHT)
keep = s3d.cylinder("Hub keep", 2 * HUB_RADIUS, BODY_HEIGHT - CAVITY_FLOOR_HEIGHT)
s3d.cut(channel, keep)
s3d.at(channel, z=CAVITY_FLOOR_HEIGHT)
s3d.cut(body, channel)