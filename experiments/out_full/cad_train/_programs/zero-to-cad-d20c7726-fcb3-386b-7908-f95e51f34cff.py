import sand3d as s3d

OUTER_DIAMETER = 80.0
LENGTH = 30.0
WALL_THICKNESS = 5.0
CHAMFER_SIZE = 1.0
MOUNTING_HOLE_DIAMETER = 4.0
MOUNTING_HOLE_OFFSET = 15.0
NUM_HOLES = 4
RIB_THICKNESS = 2.0

ring = s3d.revolve("Ring", [(35.0, 0.0), (40.0, 0.0), (40.0, 29.0), (39.0, 30.0), (36.0, 30.0), (35.0, 29.0)])
rib = s3d.box("Rib", RIB_THICKNESS, WALL_THICKNESS, LENGTH)
rib = s3d.at(rib, x=34.0)
s3d.join(ring, rib)