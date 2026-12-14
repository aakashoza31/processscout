import sand3d as s3d
import math

OUTER_FLAT_DISTANCE = 30.0
NUT_HEIGHT = 15.0
SHELL_THICKNESS = 1.0
CHAMFER_DISTANCE = 0.5
BOLT_HOLE_DIAMETER = 10.0
TAB_WIDTH = 8.0
TAB_HEIGHT = 12.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 1.0
RIB_SPACING = 6.0

outer_diameter = OUTER_FLAT_DISTANCE / math.sin(math.radians(30))
outer_radius = outer_diameter / 2
inner_diameter = (OUTER_FLAT_DISTANCE - 2 * SHELL_THICKNESS) / math.sin(math.radians(30))
x_offset = (outer_radius + TAB_WIDTH / 2 - outer_radius) / 2
inner_x = outer_radius - x_offset
base = s3d.at(s3d.extrude("outer hex", s3d.polygon(6, outer_diameter), NUT_HEIGHT), x=-x_offset)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, NUT_HEIGHT), x=inner_x)
s3d.join(base, tab)
cavity = s3d.at(s3d.extrude("hex cavity", s3d.polygon(6, inner_diameter), NUT_HEIGHT - 2 * SHELL_THICKNESS), x=-x_offset, z=SHELL_THICKNESS)
inner_tab = s3d.at(s3d.box("tab cavity", TAB_WIDTH - 2 * SHELL_THICKNESS, TAB_HEIGHT - 2 * SHELL_THICKNESS, NUT_HEIGHT - 2 * SHELL_THICKNESS), x=inner_x, z=SHELL_THICKNESS)
s3d.join(cavity, inner_tab)
s3d.cut(base, cavity)
s3d.hole(base, BOLT_HOLE_DIAMETER)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=30)
