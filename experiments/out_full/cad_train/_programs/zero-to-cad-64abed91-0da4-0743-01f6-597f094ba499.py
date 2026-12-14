import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 8.0
RIB_WIDTH = 6.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 30.0
SLOT_DEPTH = 4.0
CENTRAL_HOLE_DIAMETER = 6.0
CHAMFER_DIST = 1.0

OVERALL_WIDTH = ARM_WIDTH + 2 * RIB_WIDTH
solid = s3d.box("solid", ARM_LENGTH, OVERALL_WIDTH, ARM_THICKNESS)
s3d.pocket(solid, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=SLOT_DEPTH,
           on=[s3d.Frame((-ARM_LENGTH / 4, 0, ARM_THICKNESS)), s3d.Frame((ARM_LENGTH / 4, 0, ARM_THICKNESS))])
s3d.hole(solid, CENTRAL_HOLE_DIAMETER,
         on=s3d.Frame((0, 0, ARM_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.chamfer(solid, CHAMFER_DIST, edges="all", angle=30)
