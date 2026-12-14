import sand3d as s3d

OUTER_RADIUS = 30
WALL_THICKNESS = 8
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
RAIL_HEIGHT = 70
EXTERNAL_FILLET = 2
CHAMFER_DISTANCE = 0.5
TAB_WIDTH = 12
TAB_HEIGHT = 15
TAB_DEPTH = 6
TAB_OFFSET = 8
HOLE_DIAMETER = 5
HOLE_SPACING = 7
GROOVE_WIDTH = 8
GROOVE_DEPTH = 4
SLOT_WIDTH = 10
SLOT_DEPTH = 5
RIB_THICKNESS = 1
RIB_HEIGHT = RAIL_HEIGHT / 3

rail = s3d.tube("rail", OUTER_RADIUS * 2, INNER_RADIUS * 2, RAIL_HEIGHT)
s3d.fillet(rail, EXTERNAL_FILLET, edges="top bottom")
tab_x = OUTER_RADIUS - TAB_OFFSET
tabs = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, TAB_DEPTH), x=-tab_x)
other_tab = s3d.at(s3d.copy(tabs), x=tab_x)
s3d.join(rail, tabs, other_tab)
for_x = s3d.grid(1, 1).move(x=-tab_x)
s3d.hole(rail, HOLE_DIAMETER, on=for_x.move(y=TAB_HEIGHT / 3))
s3d.hole(rail, HOLE_DIAMETER, on=for_x.move(y=-TAB_HEIGHT / 3))
for_x = s3d.grid(1, 1).move(x=tab_x)
s3d.hole(rail, HOLE_DIAMETER, on=for_x.move(y=TAB_HEIGHT / 3))
s3d.hole(rail, HOLE_DIAMETER, on=for_x.move(y=-TAB_HEIGHT / 3))
rib = s3d.tube("rib", INNER_RADIUS * 2, (INNER_RADIUS - RIB_THICKNESS) * 2, RIB_HEIGHT)
rib = s3d.at(rib, z=RAIL_HEIGHT / 3)
s3d.join(rail, rib)