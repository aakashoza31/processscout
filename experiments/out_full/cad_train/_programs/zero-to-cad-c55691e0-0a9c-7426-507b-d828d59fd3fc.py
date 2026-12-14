import sand3d as s3d

BLOCK_LENGTH = 40.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 20.0
RIB_LENGTH = 30.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 10.0
ARM_LENGTH = 30.0
ARM_WIDTH = 12.0
THREAD_DIA = 4.0
HOLE_DEPTH = 12.0
CHAMFER_SIZE = 1.0

body = s3d.box("Assembly", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
rib = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=BLOCK_HEIGHT)
s3d.join(body, rib)
arm_offset = BLOCK_LENGTH / 2 + ARM_LENGTH / 2
arms = s3d.at(s3d.box("Arm", ARM_LENGTH, ARM_WIDTH, BLOCK_HEIGHT), on=s3d.ring(4, arm_offset), z=0)
s3d.join(body, arms)
s3d.chamfer(body, CHAMFER_SIZE, edges="side")
s3d.hole(body, THREAD_DIA, depth=HOLE_DEPTH, on=s3d.ring(4, arm_offset).move(z=BLOCK_HEIGHT + RIB_HEIGHT))