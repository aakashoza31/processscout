import sand3d as s3d

BASE_X = 80
BASE_Y = 60
BASE_T = 6
RAIL_X = 48
RAIL_Y = 18
RAIL_H = 10
HOLE_D = 2
HOLE_SPACING = 28

base = s3d.box("base", BASE_X, BASE_Y, BASE_T)
rail = s3d.at(s3d.box("raised_bar", RAIL_X, RAIL_Y, RAIL_H), z=BASE_T)
s3d.join(base, rail)
s3d.hole(base, HOLE_D, on=s3d.grid(2, 1, HOLE_SPACING), depth=RAIL_H)
