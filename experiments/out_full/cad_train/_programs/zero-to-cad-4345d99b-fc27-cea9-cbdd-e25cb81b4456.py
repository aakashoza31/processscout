import sand3d as s3d

THICKNESS = 2.0
INNER_RADIUS = 30.0
OUTER_RADIUS = 45.0
SPLINE_AMPLITUDE = 2.0
SLOT_WIDTH = 5.0
RADIAL_DEPTH = OUTER_RADIUS - INNER_RADIUS
MID_RADIUS = (OUTER_RADIUS + INNER_RADIUS) / 2
CUTTER_DEPTH = THICKNESS + 2.0

outline = s3d.spline([(45, 0), (32.82, 32.82), (0, 43), (-32.82, 32.82), (-45, 0), (-30.41, -30.41), (0, -47), (30.41, -30.41)], closed=True)
ring = s3d.extrude("Ring", outline, THICKNESS)
s3d.hole(ring, 2 * INNER_RADIUS)
slot_tool = s3d.box("Slot cutter", SLOT_WIDTH, RADIAL_DEPTH, CUTTER_DEPTH)
slot_tool = s3d.at(slot_tool, z=-1)
s3d.cut(ring, s3d.at(slot_tool, on=s3d.ring(8, MID_RADIUS)))