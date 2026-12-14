import sand3d as s3d

PLATE_WIDTH = 63.5
PLATE_HEIGHT = 66.675
PLATE_THICKNESS = 6.35
LOWER_EXTENSION = 3.175
LARGE_HOLE_RADIUS = 9.525
SMALL_HOLE_RADIUS = 3.175
TAB_WIDTH = 9.525
TAB_HEIGHT = 9.525
TAB_PROJECTION = 7.9375

# X translation centres the source layout's combined plate-and-tab bounding box.
LAYOUT_X = 2.258
plate = s3d.at(s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS), x=LAYOUT_X)
# Hole centres are measured from the source layout, rounded to 0.01 mm.
large_hole = (LAYOUT_X, 17.46)
small_hole = (LAYOUT_X, -17.46)
# Source tab-centre coordinates relative to plate centre, rounded to 0.01 mm.
tab_centres = [(18.38, 23.81), (-29.24, 23.81), (-14.96, -19.05), (4.09, -19.05)]
tabs = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, TAB_PROJECTION), on=[s3d.Frame((x, y, PLATE_THICKNESS)) for x, y in tab_centres])
s3d.join(plate, tabs)
s3d.hole(plate, 2 * LARGE_HOLE_RADIUS, on=large_hole)
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=small_hole)