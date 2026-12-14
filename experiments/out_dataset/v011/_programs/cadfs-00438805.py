import sand3d as s3d

TOWER_WIDTH = 10
TOWER_DEPTH = 40
TOWER_HEIGHT = 30
FLANGE_WIDTH = 30
FLANGE_DEPTH = 60
FLANGE_THICKNESS = 5
SMALL_HOLE_DIAMETER = 3.2
LARGE_HOLE_DIAMETER = 5
SIDE_HOLE_DIAMETER = 8
MOUNT_HOLE_DIAMETER = 3

tower = s3d.at(s3d.box("Bracket", TOWER_WIDTH, TOWER_DEPTH, TOWER_HEIGHT), x=15)
flange = s3d.at(s3d.box("Flange", FLANGE_WIDTH, FLANGE_DEPTH, FLANGE_THICKNESS), x=-5)
s3d.join(tower, flange)
s3d.hole(tower, SMALL_HOLE_DIAMETER, depth=TOWER_DEPTH + 2, on=s3d.grid(2, 2, 12, 21).move(x=-5, z=4.5))
s3d.hole(tower, LARGE_HOLE_DIAMETER, depth=FLANGE_DEPTH + 2, on=s3d.grid(1, 2, 0, 50).move(x=-5, z=15))
s3d.hole(tower, SIDE_HOLE_DIAMETER, depth=TOWER_WIDTH + 2, on=s3d.Frame((10, 0, 20), normal=(1, 0, 0)))
s3d.hole(tower, MOUNT_HOLE_DIAMETER, depth=TOWER_HEIGHT + 2, on=s3d.grid(2, 1, 6).move(x=15))