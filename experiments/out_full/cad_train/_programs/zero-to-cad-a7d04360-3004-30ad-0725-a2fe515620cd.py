import sand3d as s3d

OVERALL_SPAN = 80
ARM_LENGTH = 30
ARM_WIDTH = 12
CENTRAL_SQUARE = 20
PLATE_THICKNESS = 3
RIB_HEIGHT = 2
RIB_WIDTH = 14
RIB_ARM_LENGTH = 20
HOLE_DIAMETER = 5
HOLE_OFFSET_FROM_OUTER = 8
HOLE_DEPTH = 2
FILLET_RADIUS = 0.3
CHAMFER_DISTANCE = 0.5
POCKET_DEPTH = 1.0
POCKET_WIDTH = 10
POCKET_LENGTH = 20

base = s3d.extrude("base", s3d.rect(CENTRAL_SQUARE, CENTRAL_SQUARE), PLATE_THICKNESS)
arm_offset = CENTRAL_SQUARE / 2 + ARM_LENGTH / 2
arm = s3d.extrude("base arm", s3d.rect(ARM_WIDTH, ARM_LENGTH), PLATE_THICKNESS)
base = s3d.join(base, s3d.at(arm, on=[s3d.Frame((0, arm_offset, 0)), s3d.Frame((0, -arm_offset, 0))]))
arm_x = s3d.extrude("base side arm", s3d.rect(ARM_LENGTH, ARM_WIDTH), PLATE_THICKNESS)
base = s3d.join(base, s3d.at(arm_x, on=[s3d.Frame((arm_offset, 0, 0)), s3d.Frame((-arm_offset, 0, 0))]))
s3d.fillet(base, FILLET_RADIUS, edges="side")
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_WIDTH), RIB_HEIGHT, on=s3d.Frame((0, 0, PLATE_THICKNESS)))
rib_offset = RIB_WIDTH / 2 + RIB_ARM_LENGTH / 2
rib_arm = s3d.extrude("rib arm", s3d.rect(RIB_WIDTH, RIB_ARM_LENGTH), RIB_HEIGHT, on=s3d.Frame((0, 0, PLATE_THICKNESS)))
rib = s3d.join(rib, s3d.at(rib_arm, on=[s3d.Frame((0, rib_offset, PLATE_THICKNESS)), s3d.Frame((0, -rib_offset, PLATE_THICKNESS))]))
rib_x = s3d.extrude("rib side arm", s3d.rect(RIB_ARM_LENGTH, RIB_WIDTH), RIB_HEIGHT, on=s3d.Frame((0, 0, PLATE_THICKNESS)))
rib = s3d.join(rib, s3d.at(rib_x, on=[s3d.Frame((rib_offset, 0, PLATE_THICKNESS)), s3d.Frame((-rib_offset, 0, PLATE_THICKNESS))]))
part = s3d.join(base, rib)
hole_position = CENTRAL_SQUARE / 2 + ARM_LENGTH - HOLE_OFFSET_FROM_OUTER
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[s3d.Frame((0, hole_position, PLATE_THICKNESS)), s3d.Frame((0, -hole_position, PLATE_THICKNESS)), s3d.Frame((hole_position, 0, PLATE_THICKNESS)), s3d.Frame((-hole_position, 0, PLATE_THICKNESS))])
s3d.chamfer(part, CHAMFER_DISTANCE, edges="top", angle=45)
pocket = s3d.extrude("back pocket", s3d.rect(POCKET_WIDTH, POCKET_LENGTH), POCKET_DEPTH)
s3d.cut(part, s3d.at(pocket, on=s3d.grid(2, 2, POCKET_WIDTH, POCKET_LENGTH)))