import sand3d as s3d
BLOCK_LENGTH = 70.0
BLOCK_WIDTH = 45.0
BLOCK_HEIGHT = 20.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 10.0
HOLE_DIAMETER = 12.0
CHAMFER_SIZE = 1.0
FILLET_RADIUS = 2.0
RIB_THICKNESS = 5.0
RIB_HEIGHT = 8.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_SPACING = 40.0

part = s3d.box("part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, RIB_THICKNESS), x=BLOCK_LENGTH / 2 + RIB_THICKNESS / 2, z=(BLOCK_HEIGHT-RIB_THICKNESS)/2)
rib_other = s3d.transform(s3d.copy(ribs), mirror="x")
s3d.join(part, ribs, rib_other)
s3d.hole(part, HOLE_DIAMETER, on=(0, 0))
s3d.hole(part, MOUNT_HOLE_DIA, on=[(-MOUNT_HOLE_SPACING/2, 0), (MOUNT_HOLE_SPACING/2, 0)])
s3d.chamfer(part, CHAMFER_SIZE, edges="top")
s3d.fillet(part, FILLET_RADIUS, edges="bottom")