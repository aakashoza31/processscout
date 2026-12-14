import sand3d as s3d

ARM_LENGTH = 30
ARM_WIDTH = 12
CENTRAL_WIDTH = 10
THICKNESS = 4
SLOT_LENGTH = 15
SLOT_WIDTH = 6
SLOT_DEPTH = 2
SLOT_OFFSET = 5
CHAMFER = 0.5

body = s3d.extrude("Cross", s3d.rect(ARM_WIDTH, ARM_LENGTH * 2 + CENTRAL_WIDTH), THICKNESS)
bar = s3d.extrude("Crossbar", s3d.rect(ARM_LENGTH * 2 + CENTRAL_WIDTH, ARM_WIDTH), THICKNESS)
body = s3d.join(body, bar)
body = s3d.pocket(body, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=SLOT_DEPTH, on=s3d.ring(4, CENTRAL_WIDTH / 2 + SLOT_OFFSET + SLOT_LENGTH / 2).move(z=THICKNESS))
s3d.chamfer(body, CHAMFER, edges="side")