import sand3d as s3d

KNOB_RADIUS = 25.0
KNOB_HEIGHT = 15.0
SHAFT_RADIUS = 8.0
SHAFT_HEIGHT = 5.0
RING_OUTER_RADIUS = 35.0
RING_THICKNESS = 5.0
INNER_RING_RADIUS = KNOB_RADIUS + RING_THICKNESS
RIB_WIDTH = 2.0
RIB_HEIGHT = 3.0
RIB_DEPTH = 4.0
RIB_COUNT = 12
MOUNT_HOLE_RADIUS = 5.0
MOUNT_HOLE_DEPTH = 8.0
CHAMFER_SIZE = 0.5
CONNECTOR_HEIGHT = 1.0

base = s3d.cylinder("knob", 2 * KNOB_RADIUS, KNOB_HEIGHT)
shaft = s3d.at(s3d.cylinder("shaft", 2 * SHAFT_RADIUS, SHAFT_HEIGHT), z=KNOB_HEIGHT)
s3d.join(base, shaft)
ring = s3d.tube("outer ring", 2 * RING_OUTER_RADIUS, 2 * INNER_RING_RADIUS, KNOB_HEIGHT)
ribs = s3d.at(s3d.box("rib", RIB_DEPTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, RING_OUTER_RADIUS), y=-RIB_WIDTH / 2, z=-RIB_HEIGHT / 2)
s3d.join(ring, ribs)
connector = s3d.at(s3d.cylinder("connector", 2 * INNER_RING_RADIUS, CONNECTOR_HEIGHT), z=KNOB_HEIGHT - CONNECTOR_HEIGHT)
s3d.join(base, ring, connector)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
s3d.hole(base, 2 * MOUNT_HOLE_RADIUS, depth=MOUNT_HOLE_DEPTH, on=(0, 0, KNOB_HEIGHT + SHAFT_HEIGHT))