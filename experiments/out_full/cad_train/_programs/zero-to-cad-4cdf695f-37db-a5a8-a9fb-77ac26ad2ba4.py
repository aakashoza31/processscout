import sand3d as s3d

ARM_EXTENT = 40
ARM_WIDTH = 15
THICKNESS = 10
SLOT_WIDTH = 6
SLOT_LENGTH = 30
SLOT_DEPTH = THICKNESS * 0.6
RIB_THICKNESS = 2
RIB_HEIGHT = 5
HOLE_DIAMETER = 4
COUNTERSINK_ANGLE = 90
HOLE_OFFSET = 12
CHAMFER = 0.5

ARM_LENGTH = ARM_EXTENT * 2 + ARM_WIDTH
RIB_X_OFFSET = ARM_EXTENT + RIB_THICKNESS / 2
BASE_Z = RIB_HEIGHT / 2

cross = s3d.extrude("Cross", s3d.rect(ARM_WIDTH, ARM_LENGTH), THICKNESS)
cross = s3d.at(cross, z=BASE_Z)
arm = s3d.at(s3d.extrude("Horizontal arm", s3d.rect(ARM_LENGTH, ARM_WIDTH), THICKNESS), z=BASE_Z)
s3d.join(cross, arm)

s3d.pocket(cross, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=SLOT_DEPTH, on=cross.face("top"))
s3d.hole(cross, HOLE_DIAMETER, on=[(0, 0), (HOLE_OFFSET, HOLE_OFFSET), (-HOLE_OFFSET, HOLE_OFFSET)])

ribs = [
    s3d.at(s3d.box("Rib X+", RIB_THICKNESS, ARM_WIDTH, RIB_HEIGHT), x=RIB_X_OFFSET),
    s3d.at(s3d.box("Rib X-", RIB_THICKNESS, ARM_WIDTH, RIB_HEIGHT), x=-RIB_X_OFFSET),
    s3d.at(s3d.box("Rib Y+", ARM_WIDTH, RIB_THICKNESS, RIB_HEIGHT), y=RIB_X_OFFSET),
    s3d.at(s3d.box("Rib Y-", ARM_WIDTH, RIB_THICKNESS, RIB_HEIGHT), y=-RIB_X_OFFSET),
]
s3d.join(cross, ribs)
s3d.chamfer(cross, CHAMFER, edges="all")