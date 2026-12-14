import sand3d as s3d
OUTER_HALF_WIDTH = 105.0
OUTER_HALF_DEPTH = 90.0
WALL_THICKNESS = 4.0
FLOOR_THICKNESS = 2.5
WALL_HEIGHT = 30.0
INNER_HALF_WIDTH = OUTER_HALF_WIDTH - WALL_THICKNESS
INNER_HALF_DEPTH = OUTER_HALF_DEPTH - WALL_THICKNESS
RIB_WIDTH = 10.0
RIB_HEIGHT = 2.0
RIB_DEPTH = 25.0
SMALL_HOLE_RADIUS = 2.0
LARGE_HOLE_RADIUS = 7.5
HOLE_HEIGHT = 15.0
CORNER_SUPPORT_WIDTH = 8.0
CORNER_SUPPORT_DEPTH = 20.0
CORNER_SUPPORT_HEIGHT = 14.5
SUPPORT_SLOPE = 12.0

base = s3d.box("tray", 2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_DEPTH, FLOOR_THICKNESS)
front = s3d.at(s3d.box("front wall", 2 * OUTER_HALF_WIDTH, WALL_THICKNESS, WALL_HEIGHT), y=-OUTER_HALF_DEPTH + WALL_THICKNESS / 2)
back = s3d.at(s3d.box("back wall", 2 * OUTER_HALF_WIDTH, WALL_THICKNESS, WALL_HEIGHT), y=OUTER_HALF_DEPTH - WALL_THICKNESS / 2)
left = s3d.at(s3d.box("left wall", WALL_THICKNESS, 2 * INNER_HALF_DEPTH, WALL_HEIGHT), x=-OUTER_HALF_WIDTH + WALL_THICKNESS / 2)
right = s3d.at(s3d.box("right wall", WALL_THICKNESS, 2 * INNER_HALF_DEPTH, WALL_HEIGHT), x=OUTER_HALF_WIDTH - WALL_THICKNESS / 2)
s3d.join(base, front, back, left, right)
rail_offset = 15.0
rails = s3d.at(s3d.box("floor rails", RIB_WIDTH, 2 * INNER_HALF_DEPTH - 8.0, RIB_HEIGHT), on=[s3d.Frame((-rail_offset, 0, FLOOR_THICKNESS)), s3d.Frame((rail_offset, 0, FLOOR_THICKNESS))])
s3d.join(base, rails)
divider = s3d.at(s3d.box("center divider", 2 * INNER_HALF_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=FLOOR_THICKNESS)
s3d.join(base, divider)
corner_x = OUTER_HALF_WIDTH - WALL_THICKNESS - CORNER_SUPPORT_WIDTH / 2
corner_y = OUTER_HALF_DEPTH - WALL_THICKNESS - CORNER_SUPPORT_DEPTH / 2
gusset = s3d.wedge("corner gussets", CORNER_SUPPORT_WIDTH, CORNER_SUPPORT_DEPTH, CORNER_SUPPORT_HEIGHT, top=0)
gussets = s3d.at(gusset, on=[s3d.Frame((-corner_x, -corner_y, FLOOR_THICKNESS)), s3d.Frame((-corner_x, corner_y, FLOOR_THICKNESS)), s3d.Frame((corner_x, -corner_y, FLOOR_THICKNESS)), s3d.Frame((corner_x, corner_y, FLOOR_THICKNESS))])
s3d.join(base, gussets)
s3d.hole(base, 2 * LARGE_HOLE_RADIUS, on=[s3d.Frame((-OUTER_HALF_WIDTH, -65.0, HOLE_HEIGHT), normal=(1,0,0)), s3d.Frame((-OUTER_HALF_WIDTH, 65.0, HOLE_HEIGHT), normal=(1,0,0)), s3d.Frame((OUTER_HALF_WIDTH, -65.0, HOLE_HEIGHT), normal=(1,0,0)), s3d.Frame((OUTER_HALF_WIDTH, 65.0, HOLE_HEIGHT), normal=(1,0,0))])
s3d.hole(base, 2 * SMALL_HOLE_RADIUS, on=[s3d.Frame((-75.0, -OUTER_HALF_DEPTH, HOLE_HEIGHT), normal=(0,1,0)), s3d.Frame((75.0, -OUTER_HALF_DEPTH, HOLE_HEIGHT), normal=(0,1,0)), s3d.Frame((0, -OUTER_HALF_DEPTH, HOLE_HEIGHT), normal=(0,1,0)), s3d.Frame((-75.0, OUTER_HALF_DEPTH, HOLE_HEIGHT), normal=(0,1,0)), s3d.Frame((75.0, OUTER_HALF_DEPTH, HOLE_HEIGHT), normal=(0,1,0)), s3d.Frame((0, OUTER_HALF_DEPTH, HOLE_HEIGHT), normal=(0,1,0))])