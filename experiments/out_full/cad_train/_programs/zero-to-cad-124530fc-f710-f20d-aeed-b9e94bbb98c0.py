import sand3d as s3d
BRACKET_LENGTH = 80
BRACKET_WIDTH = 30
BRACKET_THICKNESS = 8
RIM_THICKNESS = 4
OUTER_RIM_FILLET_RADIUS = 5
EDGE_CHAMFER = 1
HOLE_DIAMETER = 5
HOLE_PITCH = 15
HOLE_PATTERN_COUNT = 5
RIB_HEIGHT = 5
RIB_THICKNESS = 4
RIB_LENGTH = BRACKET_LENGTH - 2 * RIM_THICKNESS
TAB_LENGTH = 12
TAB_WIDTH = 10
outer = s3d.extrude("Bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH, r=OUTER_RIM_FILLET_RADIUS), BRACKET_THICKNESS, on=s3d.Frame((6, 0, 5)))
opening = s3d.extrude("Opening", s3d.rect(BRACKET_LENGTH - 2 * RIM_THICKNESS, BRACKET_WIDTH - 2 * RIM_THICKNESS, r=OUTER_RIM_FILLET_RADIUS), BRACKET_THICKNESS + 2, on=s3d.Frame((6, 0, 4)))
s3d.cut(outer, opening)
s3d.chamfer(outer, EDGE_CHAMFER, edges="all", angle=30)
rib_y = BRACKET_WIDTH / 2 - RIM_THICKNESS - RIB_THICKNESS / 2
rib_a = s3d.box("Rib", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT)
rib_a = s3d.at(rib_a, x=6, y=rib_y, z=0)
rib_b = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT), x=6, y=-rib_y, z=0)
s3d.join(outer, rib_a, rib_b)
tab = s3d.at(s3d.box("Mounting tab", TAB_LENGTH, TAB_WIDTH, BRACKET_THICKNESS), x=-40, z=5)
s3d.join(outer, tab)