import sand3d as s3d

WIDTH = 80.0
DEPTH = 40.0
HEIGHT = 20.0
HOLE_DIAMETER = 10.0
EMBOSS_WIDTH = 12.0
EMBOSS_HEIGHT = 6.0
EMBOSS_DEPTH = 4.0
CHAMFER = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 8.0
RIB_SPACING = 20.0

base = s3d.extrude("Spacer", s3d.rect(WIDTH, DEPTH), HEIGHT)
s3d.chamfer(base, CHAMFER, edges="top")
emboss = s3d.extrude("Side emboss", s3d.rect(EMBOSS_DEPTH, EMBOSS_WIDTH), EMBOSS_HEIGHT)
emboss = s3d.at(emboss, x=WIDTH / 2 + EMBOSS_DEPTH / 2, z=HEIGHT / 2 - EMBOSS_HEIGHT / 2)
emboss_other = s3d.transform(s3d.copy(emboss), mirror="x")
s3d.join(base, emboss, emboss_other)
s3d.hole(base, HOLE_DIAMETER, on=(0, 0))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, WIDTH - 2 * MOUNT_HOLE_OFFSET, DEPTH - 2 * MOUNT_HOLE_OFFSET))
s3d.chamfer(base, CHAMFER, edges="top")