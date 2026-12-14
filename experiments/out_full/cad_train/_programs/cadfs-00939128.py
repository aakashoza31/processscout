import sand3d as s3d

OUTER_RADIUS = 101.6
INNER_RADIUS = 95.25
WALL_BOTTOM = 25.4
WALL_HEIGHT = 76.2
BAR_WIDTH = 12.7
BAR_LENGTH = 2 * 97.79
BAR_BOTTOM = 25.4
BAR_HEIGHT = 12.7
BAR_X_CENTER = 3.91
BAR_Y_CENTER = 1.84
HOLE_DIAMETER = 6.35
HOLE_HEIGHT = 39.78
RADIAL_HOLE_DEPTH = 30.0

wall = s3d.cylinder("wall", 2 * OUTER_RADIUS, WALL_HEIGHT)
s3d.hole(wall, 2 * INNER_RADIUS, depth=WALL_HEIGHT)

bar_one = s3d.box("bar across Y", BAR_WIDTH, BAR_LENGTH, BAR_HEIGHT)
bar_one = s3d.at(bar_one, x=BAR_X_CENTER, y=BAR_Y_CENTER, z=BAR_BOTTOM - WALL_BOTTOM)
bar_two = s3d.box("bar across X", BAR_LENGTH, BAR_WIDTH, BAR_HEIGHT)
bar_two = s3d.at(bar_two, z=BAR_BOTTOM - WALL_BOTTOM)
s3d.join(wall, bar_one, bar_two)

radial_tool = s3d.cylinder("radial hole tool", HOLE_DIAMETER, RADIAL_HOLE_DEPTH)
radial_tool = s3d.at(radial_tool, y=-OUTER_RADIUS + RADIAL_HOLE_DEPTH / 2, z=HOLE_HEIGHT - WALL_BOTTOM, rx=90)
s3d.cut(wall, radial_tool)