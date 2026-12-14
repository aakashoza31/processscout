import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 50.0
RING_THICKNESS = 10.0
HOLE_DIAMETER = 8.0
KNURL_HEIGHT = 1.5
KNURL_WIDTH = 2.0
KNURL_COUNT = 30
CHAMFER_DISTANCE = 0.8
INNER_SLOT_WIDTH = 4.0
INNER_SLOT_LENGTH = 12.0
INNER_SLOT_DEPTH = 2.5

ring = s3d.extrude("base_ring", s3d.circle(OUTER_DIAMETER), RING_THICKNESS)
s3d.hole(ring, INNER_DIAMETER)
s3d.pocket(ring, s3d.rect(INNER_SLOT_WIDTH, INNER_SLOT_LENGTH), depth=RING_THICKNESS - 2.0, on=ring.face("top").move(x=INNER_DIAMETER / 2.0 - INNER_SLOT_DEPTH / 2.0))
s3d.hole(ring, HOLE_DIAMETER, on=s3d.ring(3, (OUTER_DIAMETER + INNER_DIAMETER) / 4.0))
knurl_tool = s3d.cylinder("knurl_cutter", KNURL_WIDTH, KNURL_HEIGHT + 1.0)
knurl_tools = s3d.at(knurl_tool, on=s3d.ring(KNURL_COUNT, OUTER_DIAMETER / 2.0 - KNURL_HEIGHT / 2.0), z=RING_THICKNESS - KNURL_HEIGHT)
s3d.cut(ring, knurl_tools)
s3d.chamfer(ring, CHAMFER_DISTANCE, edges="top")