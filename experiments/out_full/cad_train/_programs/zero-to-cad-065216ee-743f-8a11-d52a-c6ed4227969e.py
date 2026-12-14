import sand3d as s3d

WIDTH = 80.0
DEPTH = 60.0
HEIGHT = 12.0
SHELL_THICKNESS = 3.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
HOLE_DIAMETER = 10.0
HOLE_DEPTH = 8.0
CHAMFER = 1.0

INNER_WIDTH = WIDTH - 2 * SHELL_THICKNESS
INNER_DEPTH = DEPTH - 2 * SHELL_THICKNESS
INNER_HEIGHT = HEIGHT - SHELL_THICKNESS
RIB_CENTER_OFFSET = WIDTH / 2 + RIB_WIDTH / 2
RIB_SIDE_OFFSET = DEPTH / 2 + RIB_WIDTH / 2
RIB_VERTICAL_SIZE = HEIGHT - 2 * SHELL_THICKNESS

part = s3d.box("part", WIDTH, DEPTH, HEIGHT)
s3d.pocket(part, s3d.rect(INNER_WIDTH, INNER_DEPTH), depth=INNER_HEIGHT, on=part.face("top"))
ribs_x = s3d.at(s3d.box("rib_x", RIB_WIDTH, RIB_HEIGHT, RIB_VERTICAL_SIZE), x=RIB_CENTER_OFFSET, z=(HEIGHT-RIB_VERTICAL_SIZE)/2)
ribs_x_other = s3d.at(s3d.copy(ribs_x), x=-RIB_CENTER_OFFSET)
ribs_y = s3d.at(s3d.box("rib_y", RIB_HEIGHT, RIB_WIDTH, RIB_VERTICAL_SIZE), y=RIB_SIDE_OFFSET, z=(HEIGHT-RIB_VERTICAL_SIZE)/2)
ribs_y_other = s3d.at(s3d.copy(ribs_y), y=-RIB_SIDE_OFFSET)
s3d.join(part, ribs_x, ribs_x_other, ribs_y, ribs_y_other)
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=(0, 0))
s3d.chamfer(part, CHAMFER, edges="side", angle=45)