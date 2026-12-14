import sand3d as s3d

BLOCK_WIDTH = 70.0
BLOCK_DEPTH = 40.0
BLOCK_HEIGHT = 15.0
RIB_WIDTH = 30.0
RIB_DEPTH = 20.0
RIB_HEIGHT = 8.0
RIB_EXTRA = 5.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 10.0
MOUNT_HOLE_DIA = 3.0
MOUNT_HOLE_SPACING = 20.0
CHAMFER = 0.8
FILLET = 1.2

base = s3d.box("Model", BLOCK_WIDTH, BLOCK_DEPTH, BLOCK_HEIGHT)
rib_profile = s3d.poly([
    (-RIB_WIDTH / 2, -RIB_DEPTH / 2),
    (RIB_WIDTH / 2, -RIB_DEPTH / 2),
    (RIB_WIDTH / 2, RIB_DEPTH / 2),
    (0, RIB_DEPTH / 2 + RIB_EXTRA),
    (-RIB_WIDTH / 2, RIB_DEPTH / 2),
])
rib = s3d.extrude("Rib", rib_profile, RIB_HEIGHT, taper=CHAMFER)
rib = s3d.at(rib, z=BLOCK_HEIGHT)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.Frame((0, 0, BLOCK_HEIGHT + RIB_HEIGHT)))
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))