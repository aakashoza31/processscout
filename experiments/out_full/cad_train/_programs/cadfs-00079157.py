import sand3d as s3d

OUTER_SIDE = 86.995
WALL = 1.5875
INNER_SIDE = OUTER_SIDE - 2 * WALL
BASE_THICKNESS = WALL
WALL_HEIGHT = 31.75
BOSS_OFFSET = 25.4
BOSS_RADIUS = 5.08
BOSS_HOLE_RADIUS = 1.7145
BOSS_HEIGHT = 17.78
TAB_LENGTH = INNER_SIDE / 2 - BOSS_OFFSET - BOSS_RADIUS
TAB_WIDTH = WALL
SIDE_HOLE_RADIUS = 2.54
SIDE_HOLE_DEPTH = WALL + 2 * BASE_THICKNESS

part = s3d.box("Enclosure", OUTER_SIDE, OUTER_SIDE, BASE_THICKNESS)
north = s3d.at(s3d.box("NorthWall", OUTER_SIDE, WALL, WALL_HEIGHT), y=INNER_SIDE / 2 + WALL / 2, z=BASE_THICKNESS)
south = s3d.at(s3d.box("SouthWall", OUTER_SIDE, WALL, WALL_HEIGHT), y=-INNER_SIDE / 2 - WALL / 2, z=BASE_THICKNESS)
east = s3d.at(s3d.box("EastWall", WALL, INNER_SIDE, WALL_HEIGHT), x=INNER_SIDE / 2 + WALL / 2, z=BASE_THICKNESS)
west = s3d.at(s3d.box("WestWall", WALL, INNER_SIDE, WALL_HEIGHT), x=-INNER_SIDE / 2 - WALL / 2, z=BASE_THICKNESS)
s3d.join(part, north, south, east, west)

bosses = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=BASE_THICKNESS)
bosses = s3d.at(bosses, on=s3d.grid(2, 2, 2 * BOSS_OFFSET, 2 * BOSS_OFFSET))
s3d.join(part, bosses)

tab_center = BOSS_OFFSET + BOSS_RADIUS + TAB_LENGTH / 2
horizontal = [s3d.at(s3d.box("HorizontalTab", TAB_LENGTH, TAB_WIDTH, BOSS_HEIGHT), x=sign * tab_center, y=y, z=BASE_THICKNESS) for y in (-BOSS_OFFSET, BOSS_OFFSET) for sign in (-1, 1)]
vertical = [s3d.at(s3d.box("VerticalTab", TAB_WIDTH, TAB_LENGTH, BOSS_HEIGHT), x=x, y=sign * tab_center, z=BASE_THICKNESS) for x in (-BOSS_OFFSET, BOSS_OFFSET) for sign in (-1, 1)]
s3d.join(part, horizontal, vertical)
s3d.hole(part, 2 * BOSS_HOLE_RADIUS, on=s3d.grid(2, 2, 2 * BOSS_OFFSET, 2 * BOSS_OFFSET))

side_tool = s3d.cylinder("FrontHoleTool", 2 * SIDE_HOLE_RADIUS, SIDE_HOLE_DEPTH)
side_tool = s3d.at(side_tool, y=-OUTER_SIDE / 2 + SIDE_HOLE_DEPTH, z=6.35, rx=90)
side_tool2 = s3d.at(s3d.copy(side_tool), z=25.4)
s3d.cut(part, side_tool, side_tool2)