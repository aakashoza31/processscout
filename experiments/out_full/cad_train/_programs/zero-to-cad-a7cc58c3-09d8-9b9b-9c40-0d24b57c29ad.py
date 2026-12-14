import sand3d as s3d

OUTER_RADIUS = 30
INNER_RADIUS = 20
BRACKET_HEIGHT = 50
RIB_EXTRA = 5
RIB_HEIGHT = 10
POCKET_RADIUS = 4
POCKET_DEPTH = 8
HOLE_RADIUS = 2.5
FILLET_RADIUS = 1
WALL_THICKNESS = OUTER_RADIUS - INNER_RADIUS
TAB_WIDTH = 8
TAB_HEIGHT = 12
TAB_DEPTH = 2

bracket = s3d.extrude("Bracket", s3d.circle(OUTER_RADIUS * 2), BRACKET_HEIGHT)
s3d.hole(bracket, INNER_RADIUS * 2)
rib = s3d.at(s3d.cylinder("Rib", (OUTER_RADIUS + RIB_EXTRA) * 2, RIB_HEIGHT), z=BRACKET_HEIGHT * 0.4)
s3d.join(bracket, rib)
pocket_center = INNER_RADIUS + WALL_THICKNESS / 2
s3d.hole(bracket, POCKET_RADIUS * 2, on=(pocket_center, 0), depth=POCKET_DEPTH)
hole_center_radius = (INNER_RADIUS + OUTER_RADIUS) / 2
s3d.hole(bracket, HOLE_RADIUS * 2, on=s3d.ring(4, hole_center_radius))
tab_center_x = OUTER_RADIUS + RIB_EXTRA / 2
tab = s3d.at(s3d.box("Tab cutter", TAB_WIDTH, TAB_HEIGHT, TAB_DEPTH), x=tab_center_x)
s3d.cut(bracket, tab)
s3d.fillet(bracket, FILLET_RADIUS, edges="top")