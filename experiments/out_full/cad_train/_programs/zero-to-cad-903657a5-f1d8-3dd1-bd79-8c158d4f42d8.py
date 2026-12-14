import sand3d as s3d

OVERALL_SIZE = 80.0
ARM_LENGTH = 35.0
ARM_WIDTH = 20.0
PLATE_THICKNESS = 6.0
BOSS_THICKNESS = 12.0
BOSS_DIAMETER = 30.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = ARM_WIDTH / 2 - HOLE_DIAMETER / 2 - 2.0
FILLET_RADIUS = 2.0
POCKET_DEPTH = 2.0
POCKET_INSET = 5.0

plate = s3d.extrude("Cross plate", s3d.rect(ARM_WIDTH, ARM_LENGTH * 2), PLATE_THICKNESS)
arm = s3d.extrude("Cross arm", s3d.rect(ARM_LENGTH * 2, ARM_WIDTH), PLATE_THICKNESS)
s3d.join(plate, arm)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_THICKNESS)
s3d.join(plate, boss)
hole_frames = [s3d.Frame((HOLE_OFFSET, ARM_LENGTH, 0)), s3d.Frame((-HOLE_OFFSET, ARM_LENGTH, 0)), s3d.Frame((HOLE_OFFSET, -ARM_LENGTH, 0)), s3d.Frame((-HOLE_OFFSET, -ARM_LENGTH, 0)), s3d.Frame((ARM_LENGTH, HOLE_OFFSET, 0)), s3d.Frame((ARM_LENGTH, -HOLE_OFFSET, 0)), s3d.Frame((-ARM_LENGTH, HOLE_OFFSET, 0)), s3d.Frame((-ARM_LENGTH, -HOLE_OFFSET, 0))]
s3d.hole(plate, HOLE_DIAMETER, on=hole_frames)
