import sand3d as s3d

INNER_RADIUS = 102.362
OUTER_RADIUS = 105.664
NOTCH_RADIUS = 103.759
THICKNESS = 12.7
TOOTH_COUNT = 67
NOTCH_HALF_WIDTH = 1.6256
NOTCH_OUTER_HALF_WIDTH = 3.2

ring = s3d.extrude("serrated_ring", s3d.circle(OUTER_RADIUS * 2), THICKNESS)
s3d.hole(ring, INNER_RADIUS * 2)
notch_tool = s3d.box("notch_tool", 2 * NOTCH_OUTER_HALF_WIDTH, OUTER_RADIUS - NOTCH_RADIUS + 2, THICKNESS)
notch_tool = s3d.at(notch_tool, x=0, y=NOTCH_RADIUS + (OUTER_RADIUS - NOTCH_RADIUS + 2) / 2, z=0)
notches = s3d.at(notch_tool, on=s3d.ring(TOOTH_COUNT, 0))
s3d.cut(ring, notches)