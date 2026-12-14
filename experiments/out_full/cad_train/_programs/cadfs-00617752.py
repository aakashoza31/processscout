import sand3d as s3d
OUTER_RADIUS = 28.0
INNER_RADIUS = 26.05
RING_SPACING = 58.0
RING_HEIGHT = 50.0
RING_BOTTOM = -25.0
SEGMENT_COUNT = 96
BRIDGE_WIDTH = 3.0
BRIDGE_DEPTH = 4.0
BRIDGE_HEIGHT = 10.0

def make_ring(x):
    ring = s3d.tube("ring", OUTER_RADIUS * 2, INNER_RADIUS * 2, RING_HEIGHT)
    return s3d.at(ring, x=x)

def make_bridge(x):
    bridge = s3d.extrude("bridge", s3d.rect(BRIDGE_WIDTH, BRIDGE_DEPTH), BRIDGE_HEIGHT)
    return s3d.at(bridge, x=x, z=RING_HEIGHT / 2)

rings = [make_ring(-RING_SPACING), make_ring(0), make_ring(RING_SPACING)]
bridges = [make_bridge(-RING_SPACING / 2), make_bridge(RING_SPACING / 2)]
main = rings[0]
s3d.join(main, rings[1], rings[2], bridges)
