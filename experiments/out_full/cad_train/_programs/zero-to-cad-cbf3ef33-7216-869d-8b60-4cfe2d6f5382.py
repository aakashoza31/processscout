import sand3d as s3d
KNOB_OUTER_RADIUS = 30.0
KNOB_HEIGHT = 40.0
SHAFT_RADIUS = 12.0
KNURL_RING_COUNT = 3
KNURL_RING_WIDTH = 2.0
KNURL_RING_DEPTH = 1.5
KNURL_RING_SPACING = 4.0
CHAMFER_DISTANCE = 0.8
D_SOCKET_WIDTH = 12.0
HOLE_DIAMETER = 5.0
HOLE_COUNT = 6
HOLE_RADIUS = KNOB_OUTER_RADIUS - 10.0
CUTTER_DEPTH = KNOB_HEIGHT + 2 * KNURL_RING_DEPTH

def band(radius, z):
    outer = s3d.cylinder("knurl band", 2 * (radius + KNURL_RING_WIDTH / 2), KNURL_RING_DEPTH)
    inner = s3d.cylinder("band bore", 2 * (radius - KNURL_RING_WIDTH / 2), KNURL_RING_DEPTH + 1)
    s3d.at(inner, z=-0.5)
    s3d.cut(outer, inner)
    return s3d.at(outer, z=z - KNURL_RING_DEPTH / 2)

base = s3d.cylinder("Knob", 2 * KNOB_OUTER_RADIUS, KNOB_HEIGHT)
base = s3d.join(base, band(SHAFT_RADIUS + 6, KNOB_HEIGHT * 0.3), band(SHAFT_RADIUS + 12, KNOB_HEIGHT * 0.6), band(SHAFT_RADIUS + 18, KNOB_HEIGHT * 0.9))
s3d.hole(base, 2 * SHAFT_RADIUS)
socket = s3d.extrude("socket rectangle", s3d.rect(D_SOCKET_WIDTH, 2 * SHAFT_RADIUS), CUTTER_DEPTH)
curve = s3d.cylinder("socket curve", 2 * SHAFT_RADIUS, CUTTER_DEPTH)
s3d.at(curve, x=D_SOCKET_WIDTH / 2 - SHAFT_RADIUS)
s3d.join(socket, curve)
s3d.at(socket, z=(KNOB_HEIGHT - CUTTER_DEPTH) / 2)
s3d.cut(base, socket)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_RADIUS))