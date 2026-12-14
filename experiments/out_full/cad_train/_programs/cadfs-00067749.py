import sand3d as s3d

BASE_WIDTH = 31.75
BASE_LENGTH = 50.8
BASE_HEIGHT = 6.35
RAIL_WIDTH = 6.35
RAIL_LENGTH = 25.4
RAIL_HEIGHT = 6.35
RAIL_SPACING = 6.35

base = s3d.box("Base", BASE_WIDTH, BASE_LENGTH, BASE_HEIGHT)
rail_x_offset = RAIL_SPACING / 2 + RAIL_WIDTH / 2
rail_total_height = BASE_HEIGHT + RAIL_HEIGHT
rails = s3d.at(s3d.box("Rails", RAIL_WIDTH, RAIL_LENGTH, rail_total_height), on=[s3d.Frame((-rail_x_offset, 0, 0)), s3d.Frame((rail_x_offset, 0, 0))])
s3d.join(base, rails)