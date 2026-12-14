import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 30.0
BORE_DIAMETER = 12.0
SIDE_GROOVE_WIDTH = 10.0
SIDE_GROOVE_DEPTH = 8.0
SIDE_GROOVE_CENTER_Z = 20.0
CHAMFER_DISTANCE = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_SPACING_X = 40.0
MOUNT_SPACING_Y = 20.0
RIB_THICKNESS = 5.0
RIB_HEIGHT = 6.0
RIB_SPACING = 12.0
FILLET_RADIUS = 1.0

part = s3d.box("Part", BLOCK_WIDTH, BLOCK_HEIGHT, BLOCK_LENGTH)
s3d.hole(part, BORE_DIAMETER, on=s3d.Frame((0, 0, BLOCK_LENGTH / 2), normal=(1, 0, 0)))
s3d.pocket(part, s3d.rect(SIDE_GROOVE_WIDTH, SIDE_GROOVE_DEPTH), depth=SIDE_GROOVE_DEPTH, on=s3d.Frame((0, BLOCK_HEIGHT / 2, SIDE_GROOVE_CENTER_Z), normal=(0, 1, 0)))
s3d.chamfer(part, CHAMFER_DISTANCE, edges="top")
rib = s3d.box("Rib", RIB_THICKNESS, BLOCK_LENGTH, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(2, 1, RIB_THICKNESS + RIB_SPACING).move(x=-RIB_SPACING / 6, z=BLOCK_LENGTH))
s3d.join(part, ribs)
mount_frames = s3d.grid(2, 2, MOUNT_SPACING_X, MOUNT_SPACING_Y, on=s3d.Frame((0, 0, BLOCK_LENGTH / 2), normal=(0, 1, 0)))
s3d.hole(part, MOUNT_HOLE_DIA, on=mount_frames)