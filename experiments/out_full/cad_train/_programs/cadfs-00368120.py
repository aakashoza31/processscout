import sand3d as s3d

HALF_WIDTH = 50
HALF_HEIGHT = 35
TOWER_INNER_X = 25
NOTCH_Y = 10
BASE_DEPTH = 5
TOTAL_DEPTH = 30
TOWER_EXTENSION = TOTAL_DEPTH - BASE_DEPTH

part = s3d.extrude("Part", s3d.poly([(-HALF_WIDTH, -HALF_HEIGHT), (HALF_WIDTH, -HALF_HEIGHT), (HALF_WIDTH, HALF_HEIGHT), (TOWER_INNER_X, HALF_HEIGHT), (TOWER_INNER_X, NOTCH_Y), (-TOWER_INNER_X, NOTCH_Y), (-TOWER_INNER_X, HALF_HEIGHT), (-HALF_WIDTH, HALF_HEIGHT)]), BASE_DEPTH)
towers = s3d.extrude("Towers", s3d.rect(HALF_WIDTH - TOWER_INNER_X, HALF_HEIGHT - NOTCH_Y), TOWER_EXTENSION)
towers = s3d.at(towers, x=(TOWER_INNER_X + (HALF_WIDTH - TOWER_INNER_X) / 2), y=(HALF_HEIGHT + NOTCH_Y) / 2, z=BASE_DEPTH)
other_tower = s3d.transform(s3d.copy(towers), mirror="x")
s3d.join(part, towers, other_tower)