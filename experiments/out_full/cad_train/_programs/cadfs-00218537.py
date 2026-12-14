import sand3d as s3d

LENGTH = 152.4
WIDTH = 76.2
HEIGHT = 76.2
WALL = 3.81
LUG_WIDTH = 3.81
LUG_PROJECTION = 7.62
LUG_HEIGHT = 10.16
LUG_BOTTOM = 17.92
HOLE_RADIUS = 2.667
RAIL_LENGTH = 144.78
RAIL_WIDTH = 5.08
RAIL_HEIGHT = 5.08
RAIL_BOTTOM = 66.04

body = s3d.box("Enclosure", LENGTH, WIDTH, HEIGHT)
cavity = s3d.at(s3d.box("Cavity", LENGTH - 2 * WALL, WIDTH - 2 * WALL, HEIGHT), z=WALL)
s3d.cut(body, cavity)
rail = s3d.at(s3d.box("Inside rail", RAIL_LENGTH, RAIL_WIDTH, RAIL_HEIGHT), y=WIDTH / 2 - WALL - RAIL_WIDTH / 2, z=RAIL_BOTTOM)
s3d.join(body, rail)
lugs = s3d.at(s3d.box("Mounting tabs", LUG_WIDTH, LUG_PROJECTION, LUG_HEIGHT), x=LENGTH / 2 - LUG_WIDTH / 2, z=LUG_BOTTOM)
lug_mirror = s3d.transform(s3d.copy(lugs), mirror="x")
s3d.join(body, lugs, lug_mirror)
s3d.hole(body, HOLE_RADIUS * 2, on=[s3d.Frame((LENGTH / 2 - LUG_WIDTH / 2, 0, LUG_BOTTOM + LUG_HEIGHT / 2), normal=(0, 1, 0)), s3d.Frame((-(LENGTH / 2 - LUG_WIDTH / 2), 0, LUG_BOTTOM + LUG_HEIGHT / 2), normal=(0, 1, 0))])