import sand3d as s3d

COVER_WIDTH = 80
COVER_HEIGHT = 80
WALL_THICKNESS = 3
CORNER_RADIUS = 5
VENT_DIAMETER = 40
HOLE_DIAMETER = 5
HOLE_SPACING = 22
GRID_COUNT = 3
TAB_WIDTH = 10
TAB_HEIGHT = 20
TAB_THICKNESS = WALL_THICKNESS
TAB_HOLE_DIA = 4
TAB_OFFSET = 5
RIB_WIDTH = 6
RIB_THICKNESS = WALL_THICKNESS
RIB_OFFSET = 15
TOP_CHAMFER = 1

plate = s3d.extrude("Cover", s3d.rect(COVER_WIDTH, COVER_HEIGHT, r=CORNER_RADIUS), WALL_THICKNESS)
s3d.hole(plate, VENT_DIAMETER)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 3, HOLE_SPACING, HOLE_SPACING).move(x=0, y=0))
# Central opening replaces the omitted centre of the small-hole pattern.
# Four mounting tabs extend from the midpoints of each cover edge.
tabs = s3d.at(s3d.box("Mounting tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), x=0, y=COVER_HEIGHT / 2 + TAB_HEIGHT / 2)
tabs = s3d.join(tabs, s3d.at(s3d.box("Mounting tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), x=0, y=-COVER_HEIGHT / 2 - TAB_HEIGHT / 2))
tabs = s3d.join(tabs, s3d.at(s3d.box("Mounting tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), x=COVER_WIDTH / 2 + TAB_WIDTH / 2, y=0))
tabs = s3d.join(tabs, s3d.at(s3d.box("Mounting tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), x=-COVER_WIDTH / 2 - TAB_WIDTH / 2, y=0))
s3d.hole(tabs, TAB_HOLE_DIA, on=[(0, COVER_HEIGHT / 2 + TAB_HEIGHT / 2), (0, -COVER_HEIGHT / 2 - TAB_HEIGHT / 2), (COVER_WIDTH / 2 + TAB_WIDTH / 2, 0), (-COVER_WIDTH / 2 - TAB_WIDTH / 2, 0)])
s3d.join(plate, tabs)
vertical_rib_length = COVER_HEIGHT - 2 * RIB_OFFSET
vertical_rib = s3d.at(s3d.box("Vertical rib", RIB_WIDTH, vertical_rib_length, RIB_THICKNESS), z=WALL_THICKNESS)
s3d.join(plate, vertical_rib)
horizontal_rib_length = COVER_WIDTH - 2 * RIB_OFFSET
horizontal_rib = s3d.at(s3d.box("Horizontal rib", horizontal_rib_length, RIB_WIDTH, RIB_THICKNESS), z=WALL_THICKNESS + RIB_THICKNESS)
s3d.join(plate, horizontal_rib)
s3d.chamfer(plate, TOP_CHAMFER, edges="top")