import sand3d as s3d

BASE_WIDTH = 44.0
BASE_DEPTH = 24.5
TAB_WIDTH = 20.5
TAB_DEPTH = 4.0
BASE_THICKNESS = 3.0
WALL_HEIGHT = 20.0
WALL_THICKNESS = 3.0
HOLE_DIAMETER = 3.5
HOLE_SPACING = 5.0
CHAMFER_WIDTH = 3.0

base = s3d.extrude("base", s3d.poly([(-22, -10.25), (-22, 14.25), (22, 14.25), (22, -14.25), (2.5, -14.25), (2.5, -10.25)]), BASE_THICKNESS)
front_wall = s3d.at(s3d.box("front wall", BASE_WIDTH, WALL_THICKNESS, WALL_HEIGHT), y=-8.75, z=BASE_THICKNESS)
back_wall = s3d.at(s3d.box("back wall", BASE_WIDTH, WALL_THICKNESS, WALL_HEIGHT), y=12.75, z=BASE_THICKNESS)
s3d.hole(front_wall, HOLE_DIAMETER, on=s3d.grid(5, 1, HOLE_SPACING, on=s3d.Frame((2, -10.25, 13.27), normal=(0, -1, 0))))
s3d.hole(back_wall, HOLE_DIAMETER, on=s3d.grid(5, 1, HOLE_SPACING, on=s3d.Frame((2, 14.25, 13.27), normal=(0, 1, 0))))
s3d.join(base, front_wall, back_wall)
s3d.chamfer(base, CHAMFER_WIDTH, angle=35)