import sand3d as s3d

ARM_LENGTH = 50.0
ARM_WIDTH = 15.0
BASE_THICKNESS = 10.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_FROM_CENTER = 12.0
HOLE_PITCH = 12.0
HOLES_PER_ARM = 2
CHAMFER_DISTANCE = 1.5
FILLET_RADIUS = 0.8
OVERLAP = 1.0

arm_center_offset = ARM_LENGTH / 2 + BOSS_DIAMETER / 2 - OVERLAP
hole_first = BOSS_DIAMETER / 2 + HOLE_OFFSET_FROM_CENTER
hole_second = hole_first + HOLE_PITCH
base = s3d.box("base", BOSS_DIAMETER, BOSS_DIAMETER, BASE_THICKNESS)
arm = s3d.extrude("arm", s3d.rect(ARM_LENGTH, ARM_WIDTH, chamfer=CHAMFER_DISTANCE), BASE_THICKNESS)
arms = s3d.at(arm, on=s3d.ring(4, arm_center_offset))
s3d.join(base, arms)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(4, hole_first))
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(4, hole_second))