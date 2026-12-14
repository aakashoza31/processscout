import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 80.0
PLATE_THICKNESS = 8.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 5.0

outer_width = PLATE_WIDTH + 2 * RIB_WIDTH
outer_height = PLATE_HEIGHT + 2 * RIB_WIDTH
outer_bottom = PLATE_THICKNESS - RIB_HEIGHT

base = s3d.box("base", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
outer = s3d.at(s3d.box("outer", outer_width, outer_height, RIB_HEIGHT), z=outer_bottom)
s3d.join(base, outer)