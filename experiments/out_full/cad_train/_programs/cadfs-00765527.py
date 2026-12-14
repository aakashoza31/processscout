import sand3d as s3d

ROD_LENGTH = 69.85
ROD_RADIUS = 3.175
FLAT_HEIGHT = 2.3622
END_FLAT_LENGTH = 9.525
CUT_DEPTH = 25.4

rod = s3d.at(s3d.cylinder("Rod", 2 * ROD_RADIUS, ROD_LENGTH), ry=90, x=-ROD_LENGTH / 2, z=ROD_RADIUS)
cut_width = 2 * CUT_DEPTH
cutter_height = 2 * ROD_RADIUS
cutter = s3d.at(s3d.box("Flat cutter", END_FLAT_LENGTH, cut_width, cutter_height), x=-ROD_LENGTH / 2 + END_FLAT_LENGTH / 2, z=FLAT_HEIGHT + cutter_height / 2)
cutters = s3d.at(s3d.copy(cutter), x=ROD_LENGTH / 2 - END_FLAT_LENGTH / 2 - ROD_LENGTH / 2)
s3d.cut(rod, cutter, cutters)