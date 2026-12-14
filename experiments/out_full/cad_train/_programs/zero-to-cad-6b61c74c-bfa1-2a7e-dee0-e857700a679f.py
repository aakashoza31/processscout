import sand3d as s3d
OUTER_RADIUS = 30.0
WALL_THICKNESS = 2.0
PIPE_HEIGHT = 70.0
SLOT_WIDTH = 5.0
HOLE_DIAMETER = 6.0
CHAMFER_SIZE = 0.5

pipe = s3d.tube("OuterBody", 2 * OUTER_RADIUS, 2 * (OUTER_RADIUS - WALL_THICKNESS), PIPE_HEIGHT)
slot = s3d.at(s3d.box("SlotCutter", SLOT_WIDTH, PIPE_HEIGHT + 2, 2 * OUTER_RADIUS), x=OUTER_RADIUS - WALL_THICKNESS / 2, z=OUTER_RADIUS)
s3d.cut(pipe, slot)
hole_tool = s3d.at(s3d.cylinder("HoleCutter", HOLE_DIAMETER, 2 * OUTER_RADIUS + 2 * WALL_THICKNESS), x=-(OUTER_RADIUS + WALL_THICKNESS), z=PIPE_HEIGHT / 2, ry=90)
s3d.cut(pipe, hole_tool)
s3d.chamfer(pipe, CHAMFER_SIZE, angle=30)
