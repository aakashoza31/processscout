import sand3d as s3d

PANEL_WIDTH = 2000.0
PANEL_HEIGHT = 1700.0
PANEL_DEPTH = 50.0
WINDOW_LEFT = -963.47
WINDOW_RIGHT = 968.33
WINDOW_BOTTOM = 843.75
WINDOW_TOP = 1671.56
VERTICAL_RADIUS = 20.0
VERTICAL_START = 847.7
VERTICAL_END = 1689.07
BRACKET_RADIUS = 10.0
BRACKET_BOTTOM = 750.0
BRACKET_TOP = 950.0
BRACKET_PROJECTION = 100.0

body = s3d.box("Panel", PANEL_WIDTH, PANEL_DEPTH, PANEL_HEIGHT)
window = s3d.extrude("Window", s3d.rect(WINDOW_RIGHT - WINDOW_LEFT, WINDOW_TOP - WINDOW_BOTTOM), PANEL_DEPTH * 2.0, both=True)
window = s3d.at(window, x=(WINDOW_LEFT + WINDOW_RIGHT) / 2.0, z=(WINDOW_BOTTOM + WINDOW_TOP) / 2.0, rx=90)
s3d.cut(body, window)
upright = s3d.at(s3d.cylinder("Upright", VERTICAL_RADIUS * 2, VERTICAL_END - VERTICAL_START), z=VERTICAL_START)
s3d.join(body, upright)

bracket_top = s3d.at(s3d.cylinder("BracketTop", BRACKET_RADIUS * 2, BRACKET_PROJECTION), x=-PANEL_WIDTH / 2, y=-PANEL_DEPTH / 2 - BRACKET_PROJECTION / 2, z=BRACKET_TOP, rx=90)
bracket_side = s3d.at(s3d.cylinder("BracketSide", BRACKET_RADIUS * 2, BRACKET_TOP - BRACKET_BOTTOM), x=-PANEL_WIDTH / 2, y=-PANEL_DEPTH / 2 - BRACKET_PROJECTION, z=BRACKET_BOTTOM)
bracket_bottom = s3d.at(s3d.cylinder("BracketBottom", BRACKET_RADIUS * 2, BRACKET_PROJECTION), x=-PANEL_WIDTH / 2, y=-PANEL_DEPTH / 2 - BRACKET_PROJECTION / 2, z=BRACKET_BOTTOM, rx=90)
elbow_top = s3d.at(s3d.sphere("BracketElbow", BRACKET_RADIUS * 2), x=-PANEL_WIDTH / 2, y=-PANEL_DEPTH / 2 - BRACKET_PROJECTION, z=BRACKET_TOP)
elbow_bottom = s3d.at(s3d.sphere("BracketElbow", BRACKET_RADIUS * 2), x=-PANEL_WIDTH / 2, y=-PANEL_DEPTH / 2 - BRACKET_PROJECTION, z=BRACKET_BOTTOM)
s3d.join(body, bracket_top, bracket_side, bracket_bottom, elbow_top, elbow_bottom)