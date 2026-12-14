import sand3d as s3d

BASE_LENGTH = 136.0
BASE_WIDTH = 94.0
BASE_THICKNESS = 2.0
WALL_THICKNESS = 3.0
WALL_HEIGHT = 15.0
DIVIDER_X = -37.0
DIVIDER_THICKNESS = 3.0
DIVIDER_HEIGHT = 12.0
BOSS_OUTER_RADIUS = 5.0
BOSS_MIDDLE_RADIUS = 3.1
BOSS_INNER_RADIUS = 1.6
BOSS_HEIGHT = 10.0
BOSS_MIDDLE_HEIGHT = 13.0
BOSS_TOP_HEIGHT = 16.0
HOLE_RADIUS = 1.6
MOUNT_HOLE_RADIUS = 1.6
SMALL_HOLE_RADIUS = 1.425
CUT_DEPTH = 30.0
RAIL_HEIGHT = 5.0
RAIL_WIDTH = 5.0
RAIL_LENGTH = 53.0
RAIL_Y = -24.0
FRONT_OPENING_WIDTH = 6.0
FRONT_OPENING_HEIGHT = 5.0
SMALL_HOLE_DIAMETER = 2.0 * SMALL_HOLE_RADIUS

part = s3d.box("tray", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
walls = s3d.at(s3d.box("wall", BASE_LENGTH, WALL_THICKNESS, WALL_HEIGHT), y=BASE_WIDTH / 2.0 - WALL_THICKNESS / 2.0, z=BASE_THICKNESS)
back_wall = s3d.at(s3d.copy(walls), y=-(BASE_WIDTH / 2.0 - WALL_THICKNESS / 2.0))
side_wall = s3d.at(s3d.box("side wall", WALL_THICKNESS, BASE_WIDTH - 2.0 * WALL_THICKNESS, WALL_HEIGHT), x=-(BASE_LENGTH / 2.0 - WALL_THICKNESS / 2.0), z=BASE_THICKNESS)
other_side_wall = s3d.at(s3d.copy(side_wall), x=BASE_LENGTH / 2.0 - WALL_THICKNESS / 2.0)
divider = s3d.at(s3d.box("divider", DIVIDER_THICKNESS, BASE_WIDTH - 2.0 * WALL_THICKNESS, DIVIDER_HEIGHT), x=DIVIDER_X, z=BASE_THICKNESS)
rails = s3d.at(s3d.box("rail", RAIL_LENGTH, RAIL_WIDTH, RAIL_HEIGHT), on=[s3d.Frame(( -37.0, RAIL_Y, BASE_THICKNESS)), s3d.Frame((37.0, RAIL_Y, BASE_THICKNESS))])
part = s3d.join(part, walls, back_wall, side_wall, other_side_wall, divider, rails)

boss_positions = [(-61.5, 40.5), (-12.5, 40.5), (-61.5, -17.5), (-12.5, -17.5), (5.768, -10.8), (54.028, -12.07), (21.008, 40.0)]
for x, y in boss_positions:
    lower = s3d.at(s3d.cylinder("boss lower", 2.0 * BOSS_OUTER_RADIUS, BOSS_HEIGHT), x=x, y=y, z=BASE_THICKNESS)
    middle = s3d.at(s3d.cylinder("boss middle", 2.0 * BOSS_MIDDLE_RADIUS, BOSS_MIDDLE_HEIGHT), x=x, y=y, z=BASE_THICKNESS)
    upper = s3d.at(s3d.cylinder("boss upper", 2.0 * (BOSS_INNER_RADIUS + 0.45), BOSS_TOP_HEIGHT), x=x, y=y, z=BASE_THICKNESS)
    part = s3d.join(part, lower, middle, upper)

s3d.hole(part, 2.0 * BOSS_INNER_RADIUS, on=boss_positions)
s3d.hole(part, 2.0 * MOUNT_HOLE_RADIUS, on=[(-40.0, -27.0), (40.0, 27.0)])
s3d.hole(part, SMALL_HOLE_DIAMETER, on=[(-34.0, -12.5), (-19.0, -12.5), (1.0, -12.5), (6.0, -12.5), (30.0, -12.5), (44.5, -12.5), (-37.0, 34.0), (30.0, 34.0)])
openings = s3d.at(s3d.box("front opening", FRONT_OPENING_WIDTH, WALL_THICKNESS + 4.0, FRONT_OPENING_HEIGHT), on=[s3d.Frame((-34.0, -BASE_WIDTH / 2.0, BASE_THICKNESS)), s3d.Frame((16.0, -BASE_WIDTH / 2.0, BASE_THICKNESS))])
notch = s3d.at(s3d.box("right notch", WALL_THICKNESS + 4.0, 8.0, 7.0), x=BASE_LENGTH / 2.0, y=22.0, z=BASE_THICKNESS)
part = s3d.cut(part, openings, notch)
s3d.chamfer(part, 0.35, angle=30)