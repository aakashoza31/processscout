import sand3d as s3d
LENGTH = 3250
WIDTH = 2750
HEIGHT = 1950
WALL = 100
SIDE_OPENING_WIDTH = 890
SIDE_OPENING_HEIGHT = 1920
END_OPENING_WIDTH = 1830
END_OPENING_HEIGHT = 700
END_OPENING_BOTTOM = 788.08

outer = s3d.box("Hollow enclosure", LENGTH, WIDTH, HEIGHT)
interior = s3d.at(s3d.box("Interior cutter", LENGTH - 2 * WALL, WIDTH - 2 * WALL, HEIGHT), z=WALL)
s3d.cut(outer, interior)
side_cutter = s3d.box("Side opening cutter", LENGTH + 2 * WALL, SIDE_OPENING_WIDTH, SIDE_OPENING_HEIGHT)
s3d.cut(outer, side_cutter)
end_cutter = s3d.at(s3d.box("End opening cutter", END_OPENING_WIDTH, 2 * WALL, END_OPENING_HEIGHT), y=-WIDTH / 2, z=END_OPENING_BOTTOM)
s3d.cut(outer, end_cutter)