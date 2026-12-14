import sand3d as s3d
import math

CONDUIT_OUTER_DIAMETER = 80.0
CONDUIT_LENGTH = 100.0
WALL_THICKNESS = 2.0
RECT_WIDTH = 16.0
RECT_HEIGHT = 24.0
HOLE_DIAMETER = 4.0
HOLE_COUNT = 3
HOLE_RADIUS = 39.0
CHAMFER_SIZE = 1.0

outer = s3d.cylinder("Outer conduit", CONDUIT_OUTER_DIAMETER, CONDUIT_LENGTH)
outer_tab = s3d.at(s3d.box("Outer tab", RECT_WIDTH, RECT_HEIGHT, CONDUIT_LENGTH), x=CONDUIT_OUTER_DIAMETER / 2)
s3d.join(outer, outer_tab)
inner_radius = CONDUIT_OUTER_DIAMETER / 2 - WALL_THICKNESS
inner_rect_width = RECT_WIDTH - WALL_THICKNESS
inner_rect_height = RECT_HEIGHT - 2 * WALL_THICKNESS
cavity_length = CONDUIT_LENGTH - 2 * WALL_THICKNESS
cavity = s3d.cylinder("Inner conduit cavity", inner_radius * 2, cavity_length)
inner_tab = s3d.at(s3d.box("Inner tab cavity", inner_rect_width, inner_rect_height, cavity_length), x=CONDUIT_OUTER_DIAMETER / 2 + WALL_THICKNESS / 2)
s3d.join(cavity, inner_tab)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(outer, cavity)
s3d.chamfer(outer, CHAMFER_SIZE, edges="side", angle=30.0)
s3d.transform(outer, x=-4.0)