import sand3d as s3d
import math

OUTER_RADIUS = 40.0
INNER_RADIUS = 30.0
BRACKET_HEIGHT = 30.0
OUTER_FILLET = 2.0
INNER_FILLET = 1.0
CUTOUT_RADIUS = 12.0
CUTOUT_OFFSET = 20.0
HOLE_DIAMETER = 5.5
HOLE_SPACING = 20.0
CORNER_FILLET = 2.0

bracket = s3d.revolve("bracket", [(INNER_RADIUS, 0), (OUTER_RADIUS, 0), (OUTER_RADIUS, BRACKET_HEIGHT), (INNER_RADIUS, BRACKET_HEIGHT)])
s3d.chamfer(bracket, CORNER_FILLET, edges="all", angle=20)
s3d.cut(bracket, s3d.at(s3d.cylinder("cutout", CUTOUT_RADIUS * 2, BRACKET_HEIGHT + 2 * CORNER_FILLET), x=CUTOUT_OFFSET, z=BRACKET_HEIGHT / 2, rx=90))
holes = s3d.cylinder("mounting_holes", HOLE_DIAMETER, OUTER_RADIUS * 2 + 2 * CORNER_FILLET)
s3d.cut(bracket, s3d.at(holes, z=BRACKET_HEIGHT / 2 + HOLE_SPACING / 2, ry=90), s3d.at(s3d.copy(holes), z=BRACKET_HEIGHT / 2 - HOLE_SPACING / 2, ry=90))