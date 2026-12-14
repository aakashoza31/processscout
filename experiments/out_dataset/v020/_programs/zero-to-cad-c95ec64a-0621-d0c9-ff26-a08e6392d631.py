import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS = 25.0
HEIGHT = 10.0
RIB_HEIGHT = 2.0
RIB_EXTENSION = 1.0
CUTOUT_WIDTH = 20.0
CUTOUT_HEIGHT = 6.0
CHAMFER = 0.5
HOLE_DIAMETER = 3.0
HOLE_OFFSET_RADIUS = (OUTER_RADIUS + INNER_RADIUS) / 2.0

ring = s3d.revolve("Ring", [(INNER_RADIUS, 0), (INNER_RADIUS, HEIGHT - RIB_HEIGHT), (INNER_RADIUS + RIB_EXTENSION, HEIGHT - RIB_HEIGHT), (INNER_RADIUS + RIB_EXTENSION, HEIGHT), (OUTER_RADIUS, HEIGHT), (OUTER_RADIUS, 0)])
cutout = s3d.at(s3d.box("Cutout", CUTOUT_WIDTH, 2 * OUTER_RADIUS + 2, CUTOUT_HEIGHT), z=(HEIGHT - CUTOUT_HEIGHT) / 2)
s3d.chamfer(cutout, CHAMFER)
s3d.cut(ring, cutout)
hole_tool = s3d.at(s3d.cylinder("Hole tool", HOLE_DIAMETER, 2 * OUTER_RADIUS), x=0, y=HOLE_OFFSET_RADIUS, z=HEIGHT, ry=90)
s3d.cut(ring, hole_tool)
hole_tool_2 = s3d.at(s3d.cylinder("Hole tool 2", HOLE_DIAMETER, 2 * OUTER_RADIUS), x=0, y=-HOLE_OFFSET_RADIUS, z=HEIGHT, ry=90)
s3d.cut(ring, hole_tool_2)