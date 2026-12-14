import sand3d as s3d

PLATE_WIDTH = 152.4
PLATE_LENGTH = 6096.0
PLATE_HEIGHT = 2336.8
TAB_WIDTH = PLATE_WIDTH / 2
TAB_LENGTH = 76.2
TAB_THICKNESS = 25.4
TAB_RADIUS = 25.4

plate = s3d.at(s3d.box("Plate", PLATE_WIDTH, PLATE_LENGTH, PLATE_HEIGHT), z=TAB_THICKNESS)
for z in (0, PLATE_HEIGHT + TAB_THICKNESS):
    for y in (-1, 1):
        tab = s3d.box("Tab", TAB_WIDTH, TAB_LENGTH, TAB_THICKNESS)
        tab = s3d.at(tab, x=TAB_WIDTH / 2, y=y * (PLATE_LENGTH / 2 - TAB_LENGTH / 2), z=z)
        end_round = s3d.cylinder("Rounded tab end", 2 * TAB_RADIUS, TAB_THICKNESS)
        end_round = s3d.at(end_round, y=y * (PLATE_LENGTH / 2 - TAB_LENGTH), z=z)
        plate = s3d.join(plate, tab, end_round)