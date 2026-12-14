import sand3d as s3d

ARM_LENGTH = 45
ARM_WIDTH = 20
THICKNESS = 10
POCKET_LENGTH = 30
POCKET_WIDTH = 10
POCKET_DEPTH = 5
KEYWAY_WIDTH = 5
KEYWAY_DEPTH = 6
KEYWAY_OFFSET = 15
HOLE_DIAMETER = 5
CHAMFER_SIZE = 1

cross = s3d.join(
    s3d.box("vertical arm", ARM_WIDTH, ARM_LENGTH * 2, THICKNESS),
    s3d.box("horizontal arm", ARM_LENGTH * 2, ARM_WIDTH, THICKNESS),
)
opening = s3d.extrude("central pocket cutter", s3d.rect(POCKET_LENGTH, POCKET_WIDTH), THICKNESS)
s3d.cut(cross, opening)
s3d.pocket(cross, s3d.rect(KEYWAY_WIDTH, ARM_WIDTH + 2), depth=KEYWAY_DEPTH, on=s3d.grid(1, 2, 0, 2 * KEYWAY_OFFSET).move(z=0))
s3d.pocket(cross, s3d.rect(ARM_WIDTH + 2, KEYWAY_WIDTH), depth=KEYWAY_DEPTH, on=s3d.grid(2, 1, 2 * KEYWAY_OFFSET, 0).move(z=0))
s3d.hole(cross, HOLE_DIAMETER, on=s3d.grid(1, 2, 0, 2 * ARM_LENGTH))
s3d.hole(cross, HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * ARM_LENGTH, 0))
s3d.chamfer(cross, CHAMFER_SIZE, edges="side")