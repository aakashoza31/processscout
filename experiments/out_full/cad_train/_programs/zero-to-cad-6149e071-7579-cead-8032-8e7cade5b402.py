import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_HEIGHT = 10.0
WALL_THICKNESS = 4.0
TAB_LENGTH = 30.0
TAB_WIDTH = 20.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
LATTICE_PITCH = 5.0
LATTICE_DIAMETER = 1.0
CHAMFER_SIZE = 0.5
SPLIT_GAP = 0.2

inner_len = BRACKET_LENGTH - 2 * WALL_THICKNESS
inner_wid = BRACKET_WIDTH - 2 * WALL_THICKNESS
tab_pos = BRACKET_LENGTH / 2 + TAB_LENGTH / 2
base = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_HEIGHT)
tabs = s3d.at(s3d.box("Tabs", TAB_LENGTH, TAB_WIDTH, BRACKET_HEIGHT), on=[s3d.Frame((tab_pos, 0, 0)), s3d.Frame((-tab_pos, 0, 0))])
s3d.join(base, tabs)
opening = s3d.at(s3d.extrude("Interior opening", s3d.rect(inner_len, inner_wid), BRACKET_HEIGHT + 2 * WALL_THICKNESS), z=-WALL_THICKNESS)
s3d.cut(base, opening)