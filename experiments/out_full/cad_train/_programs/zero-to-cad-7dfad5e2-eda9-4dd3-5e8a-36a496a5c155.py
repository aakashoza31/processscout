import sand3d as s3d

WIDTH = 80.0
HEIGHT = 60.0
THICKNESS = 5.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 3.0
HOLE_DIAMETER = 12.0
NUM_HOLES = 8
HOLE_SPACING = 8.0
CHAMFER_DIST = 0.8

plate = s3d.box("plate", WIDTH, HEIGHT, THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, HEIGHT, RIB_HEIGHT), z=THICKNESS)
s3d.join(plate, rib)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING), depth=THICKNESS + RIB_HEIGHT + CHAMFER_DIST)
pocket_profile = s3d.poly([(-25, 6), (-30, 6), (-30, -6), (-25, -6)], fillet=1)
s3d.pocket(plate, pocket_profile, depth=THICKNESS)
