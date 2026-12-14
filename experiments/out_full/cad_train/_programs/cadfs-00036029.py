import sand3d as s3d

HALF_WIDTH = 152.4
HALF_HEIGHT = 114.3
PLATE_DEPTH = 2.032
TAB_CENTER_X = -146.82
TAB_CENTER_Y = 108.72
OUTER_RADIUS = 20.39
INNER_RADIUS = 12.77
SIDE_COUNT = 6

plate = s3d.box("Plate", 2 * HALF_WIDTH, 2 * HALF_HEIGHT, PLATE_DEPTH)
tab_profile = s3d.polygon(SIDE_COUNT, 2 * OUTER_RADIUS)
tab = s3d.at(s3d.extrude("Tab", tab_profile, PLATE_DEPTH), x=TAB_CENTER_X, y=TAB_CENTER_Y)
s3d.join(plate, tab)
s3d.hole(plate, INNER_RADIUS * 2, on=(TAB_CENTER_X, TAB_CENTER_Y))
s3d.transform(plate, x=0, y=0, z=0)
