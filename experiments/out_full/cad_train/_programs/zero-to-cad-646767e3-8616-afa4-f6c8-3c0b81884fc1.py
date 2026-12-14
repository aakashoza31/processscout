import sand3d as s3d

OUTER_RADIUS = 45.0
INNER_RADIUS = 30.0
HUB_OUTER_RADIUS = 30.0
HUB_INNER_RADIUS = 20.0
KNOB_HEIGHT = 15.0
HUB_HEIGHT = 12.0
VENT_RADIUS = 2.0
VENT_SPACING_ANGLE = 30.0
CHAMFER_DIST = 1.0

shell = s3d.extrude("shell", s3d.circle(OUTER_RADIUS * 2), HUB_HEIGHT, on=s3d.Frame((0, 0, KNOB_HEIGHT - HUB_HEIGHT)))
s3d.hole(shell, INNER_RADIUS * 2, depth=HUB_HEIGHT, on=(0, 0))
hub = s3d.cylinder("hub", HUB_OUTER_RADIUS * 2, HUB_HEIGHT)
boss = s3d.at(s3d.cylinder("shaft boss", HUB_INNER_RADIUS * 2, KNOB_HEIGHT - HUB_HEIGHT), z=HUB_HEIGHT)
s3d.join(hub, boss, shell)
s3d.hole(hub, VENT_RADIUS * 2, depth=KNOB_HEIGHT - (KNOB_HEIGHT - HUB_HEIGHT / 2), on=s3d.ring(12, (INNER_RADIUS + OUTER_RADIUS) / 2).move(z=KNOB_HEIGHT))
