import sand3d as s3d

WIDTH = 80.0
DEPTH = 60.0
HEIGHT = 20.0
WALL_THICKNESS = 3.0
BOSS_DIAMETER = 20.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 14.0
RIB_OFFSET = 30.0
CHAMFER = 1.0
HOLE_DIAMETER = 5.0
HOLE_MARGIN = 5.0

plate = s3d.extrude("HollowPlate", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), HEIGHT)
cavity = s3d.extrude("CavityCutter", s3d.rect(WIDTH - 2 * WALL_THICKNESS, DEPTH - 2 * WALL_THICKNESS, chamfer=CHAMFER), HEIGHT - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(plate, cavity)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, WIDTH - 2 * (WALL_THICKNESS + HOLE_MARGIN), DEPTH - 2 * (WALL_THICKNESS + HOLE_MARGIN)))