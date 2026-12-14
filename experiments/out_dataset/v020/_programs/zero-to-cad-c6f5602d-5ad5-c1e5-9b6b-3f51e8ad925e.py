import sand3d as s3d

WIDTH = 70.0
LENGTH = 30.0
THICKNESS = 2.0
TAB_WIDTH = 12.0
TAB_LENGTH = 20.0
TAB_HEIGHT = 25.0
CIRCLE_DIAMETER = 5.0
CIRCLE_SPACING = 12.0
CIRCLE_ROWS = 2
CIRCLE_COLUMNS = 4
CHAMFER = 0.8
OVERLAP = 0.5

base = s3d.at(s3d.extrude("Bracket plate", s3d.rect(WIDTH, LENGTH), THICKNESS), y=-9.75)
s3d.chamfer(base, CHAMFER, angle=30)
flat_tab = s3d.at(s3d.box("Flat tab", TAB_WIDTH, TAB_LENGTH, THICKNESS), y=LENGTH / 2 + TAB_LENGTH / 2 - OVERLAP - 9.75)
vertical_tab = s3d.at(s3d.box("Vertical tab", TAB_WIDTH, THICKNESS, TAB_HEIGHT), y=LENGTH / 2 + TAB_LENGTH - THICKNESS / 2 - 9.75, z=THICKNESS - OVERLAP)
base = s3d.join(base, flat_tab, vertical_tab)
s3d.hole(base, CIRCLE_DIAMETER, on=s3d.grid(CIRCLE_COLUMNS, CIRCLE_ROWS, CIRCLE_SPACING, CIRCLE_SPACING).move(x=-11, y=-22.75))