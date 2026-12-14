import sand3d as s3d

BASE_SIDE = 31.75
BASE_THICKNESS = 6.35
WALL_THICKNESS = 6.35
WALL_HEIGHT = 25.4
HOLE_DIAMETER = 6.35
HOLE_OFFSET = 7.9375
WALL_HOLE_HEIGHT = 19.4

base = s3d.box("base", BASE_SIDE, BASE_SIDE, BASE_THICKNESS)
wall = s3d.box("wall", WALL_THICKNESS, BASE_SIDE, WALL_HEIGHT)
wall = s3d.at(wall, x=-BASE_SIDE / 2 - WALL_THICKNESS / 2, z=0)
s3d.join(base, wall)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(1, 2, 0, 2 * HOLE_OFFSET).move(x=HOLE_OFFSET), depth=BASE_THICKNESS)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(1, 2, 0, 2 * HOLE_OFFSET).move(x=-BASE_SIDE / 2 - WALL_THICKNESS / 2, z=WALL_HOLE_HEIGHT).turn(ry=90), depth=WALL_THICKNESS)