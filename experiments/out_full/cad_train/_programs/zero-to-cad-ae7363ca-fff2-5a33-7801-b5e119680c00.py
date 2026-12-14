import sand3d as s3d
OVERALL_LENGTH = 80.0
CENTER_WIDTH = 20.0
ARM_LENGTH = 30.0
ARM_WIDTH = 15.0
SLOT_WIDTH = 5.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 6.0
POCKET_DIAMETER = 8.0
POCKET_DEPTH = 5.0
RIB_THICKNESS = 2.0
RIB_LENGTH = ARM_LENGTH - 5.0
TOTAL_WIDTH = CENTER_WIDTH + 2 * ARM_LENGTH
HOLE_OFFSET = ARM_LENGTH / 2 + CENTER_WIDTH / 2
POCKET_OFFSET = ARM_LENGTH / 2 + CENTER_WIDTH / 2 - ARM_WIDTH / 2
RIB_OFFSET = ARM_WIDTH / 2 + RIB_THICKNESS / 2

horizontal = s3d.extrude("horizontal", s3d.rect(TOTAL_WIDTH, ARM_WIDTH), OVERALL_LENGTH)
vertical = s3d.extrude("vertical", s3d.rect(ARM_WIDTH, TOTAL_WIDTH), OVERALL_LENGTH)
solid = s3d.join(horizontal, vertical)
slot = s3d.box("slot", SLOT_WIDTH, ARM_WIDTH, OVERALL_LENGTH)
solid = s3d.cut(solid, slot)
s3d.chamfer(solid, CHAMFER_DISTANCE, angle=30)
s3d.soften(solid, FILLET_RADIUS, angle=45)
s3d.hole(solid, HOLE_DIAMETER, on=s3d.ring(4, HOLE_OFFSET, angle=360))
s3d.pocket(solid, s3d.circle(POCKET_DIAMETER), depth=POCKET_DEPTH, on=s3d.ring(4, POCKET_OFFSET, angle=360))
rib = s3d.box("rib", RIB_LENGTH, RIB_THICKNESS, OVERALL_LENGTH)
ribs = s3d.at(rib, on=[s3d.Frame((0, RIB_OFFSET, 0)), s3d.Frame((0, -RIB_OFFSET, 0)), s3d.Frame((RIB_OFFSET, 0, 0)), s3d.Frame((-RIB_OFFSET, 0, 0))])
s3d.join(solid, ribs)