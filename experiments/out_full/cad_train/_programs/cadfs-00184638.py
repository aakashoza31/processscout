import sand3d as s3d

OUTER_RADIUS = 50.84
INNER_RADIUS = 31.75
PIN_RADIUS = 1.905
RING_DEPTH = 12.7
PIN_DEPTH = 63.5

ring = s3d.tube("annulus", OUTER_RADIUS * 2, INNER_RADIUS * 2, RING_DEPTH)
pins = s3d.at(s3d.cylinder("pin", PIN_RADIUS * 2, PIN_DEPTH), on=[s3d.Frame((-41.26, 23.82, 0)), s3d.Frame((41.26, 23.82, 0)), s3d.Frame((0, -47.65, 0))])
s3d.join(ring, pins)