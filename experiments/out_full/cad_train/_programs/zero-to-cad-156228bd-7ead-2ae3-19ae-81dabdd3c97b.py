import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 70.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 5.0
POCKET_SIZE = 40.0
POCKET_DEPTH = 15.0
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 60.0
RIB_WIDTH = 20.0
RIB_DEPTH = 10.0
RIB_HEIGHT = 5.0

outer = s3d.at(s3d.box("Outer block", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT), x=-5, y=-2.5)
s3d.pocket(outer, s3d.rect(POCKET_SIZE, POCKET_SIZE, r=FILLET_RADIUS), depth=POCKET_DEPTH, on=s3d.Frame((35, 32.5, OUTER_HEIGHT)))
s3d.hole(outer, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(x=-3, y=-1))
rib = s3d.at(s3d.box("Bottom rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), x=35, y=32.5)
s3d.join(outer, rib)