import sand3d as s3d
MAIN_RADIUS = 12.7
TAB_CENTER_OFFSET = MAIN_RADIUS
TAB_RADIUS = 4.7625
HOLE_RADIUS = 2.2225
THICKNESS = 5.842
HOLE_DEPTH = 25.4
plate = s3d.cylinder("plate", 2 * MAIN_RADIUS, THICKNESS)
tab = s3d.at(s3d.cylinder("tab", 2 * TAB_RADIUS, THICKNESS), y=TAB_CENTER_OFFSET)
s3d.join(plate, tab)
s3d.hole(plate, 2 * HOLE_RADIUS, on=(0, TAB_CENTER_OFFSET), depth=HOLE_DEPTH)