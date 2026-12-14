import sand3d as s3d
BRACKET_WIDTH = 80.0
BRACKET_HEIGHT = 50.0
BRACKET_THICKNESS = 10.0
WALL_THICKNESS = 4.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 12.0
KEYWAY_WIDTH = 8.0
KEYWAY_DEPTH = 5.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 15.0
HOLE_COUNT = 3
CHAMFER_SIZE = 0.8

base = s3d.extrude("ControlPanelBracket", s3d.rect(BRACKET_WIDTH, BRACKET_HEIGHT), BRACKET_THICKNESS)
opening = s3d.extrude("Opening", s3d.rect(BRACKET_WIDTH - 2 * WALL_THICKNESS, BRACKET_HEIGHT - 2 * WALL_THICKNESS), BRACKET_THICKNESS + WALL_THICKNESS)
opening = s3d.at(opening, z=-WALL_THICKNESS / 2)
s3d.cut(base, opening)
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), BRACKET_THICKNESS - WALL_THICKNESS)
ribs = s3d.at(rib, on=s3d.grid(2, 1, BRACKET_WIDTH - 2 * WALL_THICKNESS - RIB_WIDTH))
s3d.join(base, ribs)
keyway = s3d.box("Keyway", KEYWAY_WIDTH, BRACKET_THICKNESS + WALL_THICKNESS, KEYWAY_DEPTH)
keyway = s3d.at(keyway, y=BRACKET_HEIGHT / 2 + KEYWAY_WIDTH / 2 - (BRACKET_THICKNESS + WALL_THICKNESS) / 2, z=-KEYWAY_DEPTH / 2)
s3d.cut(base, keyway)
s3d.chamfer(base, CHAMFER_SIZE, edges="top bottom")