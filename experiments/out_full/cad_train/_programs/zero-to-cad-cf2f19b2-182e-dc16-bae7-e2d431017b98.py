import sand3d as s3d
LONG_LEG_LENGTH = 80.0
SHORT_LEG_LENGTH = 60.0
LEG_WIDTH = 12.0
WALL_THICKNESS = 3.0
BRACKET_THICKNESS = 12.0
FILLET_RADIUS = 2.0
TAB_WIDTH = 20.0
TAB_DEPTH = 8.0
TAB_SPACING = 10.0
HOLE_DIAMETER = 12.0
HOLE_DEPTH = 8.0
outer = s3d.poly([(-33, -30), (47, -30), (47, -18), (-21, -18), (-21, 30), (-33, 30)])
inner = s3d.poly([(-30, -27), (44, -27), (44, -21), (-24, -21), (-24, 27), (-30, 27)])
bracket = s3d.extrude("LBracket", outer, BRACKET_THICKNESS)
opening = s3d.extrude("InnerOpening", inner, BRACKET_THICKNESS)
s3d.cut(bracket, opening)
tab1 = s3d.at(s3d.box("Tab1", TAB_WIDTH, TAB_DEPTH, BRACKET_THICKNESS), x=-37, y=-10)
tab2 = s3d.at(s3d.box("Tab2", TAB_WIDTH, TAB_DEPTH, BRACKET_THICKNESS), x=-37, y=10)
s3d.join(bracket, tab1, tab2)