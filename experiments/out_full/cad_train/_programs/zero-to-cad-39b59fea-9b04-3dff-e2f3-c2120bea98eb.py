import sand3d as s3d
import math
OUTER_WIDTH_TOP = 60.0
OUTER_DEPTH_TOP = 20.0
OUTER_WIDTH_MID = 50.0
OUTER_DEPTH_MID = 25.0
OUTER_WIDTH_BOTTOM = 40.0
OUTER_DEPTH_BOTTOM = 30.0
SPACER_HEIGHT = 30.0
WALL_THICKNESS = 3.0
HOLE_DIAMETER = 6.0
COUNTERBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 5.0
CHAMFER = 1.0
TAB_WIDTH = 10.0
TAB_THICKNESS = 5.0
TAB_LENGTH = 15.0
x_slope = (OUTER_WIDTH_MID / 2 - OUTER_WIDTH_BOTTOM / 2) / (SPACER_HEIGHT * 0.5)
y_slope = (OUTER_DEPTH_BOTTOM / 2 - OUTER_DEPTH_MID / 2) / (SPACER_HEIGHT * 0.5)
inner_x_offset = WALL_THICKNESS * math.sqrt(1 + x_slope ** 2)
inner_y_offset = WALL_THICKNESS * math.sqrt(1 + y_slope ** 2)
outer = s3d.loft("SpacerOuter", s3d.at(s3d.rect(OUTER_WIDTH_BOTTOM, OUTER_DEPTH_BOTTOM), z=0), s3d.at(s3d.rect(OUTER_WIDTH_MID, OUTER_DEPTH_MID), z=SPACER_HEIGHT * 0.5), s3d.at(s3d.rect(OUTER_WIDTH_TOP, OUTER_DEPTH_TOP), z=SPACER_HEIGHT))
inner = s3d.loft("SpacerCavity", s3d.at(s3d.rect(2 * (OUTER_WIDTH_BOTTOM / 2 + x_slope * WALL_THICKNESS - inner_x_offset), 2 * (OUTER_DEPTH_BOTTOM / 2 - y_slope * WALL_THICKNESS - inner_y_offset)), z=WALL_THICKNESS), s3d.at(s3d.rect(2 * (OUTER_WIDTH_MID / 2 - inner_x_offset), 2 * (OUTER_DEPTH_MID / 2 - inner_y_offset)), z=SPACER_HEIGHT * 0.5), s3d.at(s3d.rect(2 * (OUTER_WIDTH_BOTTOM / 2 + x_slope * (SPACER_HEIGHT - WALL_THICKNESS) - inner_x_offset), 2 * (OUTER_DEPTH_BOTTOM / 2 - y_slope * (SPACER_HEIGHT - WALL_THICKNESS) - inner_y_offset)), z=SPACER_HEIGHT - WALL_THICKNESS))
s3d.cut(outer, inner)
hole_offset_x = OUTER_WIDTH_BOTTOM / 2 - WALL_THICKNESS - HOLE_DIAMETER / 2
s3d.hole(outer, HOLE_DIAMETER, on=[(-hole_offset_x, 0), (hole_offset_x, 0)], cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
s3d.chamfer(outer, CHAMFER, edges=["end", "hole.rim"], angle=30)
tab = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_THICKNESS, TAB_LENGTH), y=OUTER_DEPTH_BOTTOM / 2 - TAB_THICKNESS / 2)
s3d.join(outer, tab)