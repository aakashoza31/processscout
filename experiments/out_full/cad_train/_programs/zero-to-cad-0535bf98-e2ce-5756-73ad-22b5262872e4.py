import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0
RIB_LENGTH = 60.0
RIB_CHAMFER = 1.5
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 10.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = ARM_WIDTH * 0.6
POCKET_DEPTH = 3.0
POCKET_MARGIN = 4.0
FILLET_RADIUS = 1.0

plate = s3d.box("Parametric arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
s3d.hole(plate, SLOT_WIDTH, on=(0, 0))
# Replace the round opening with the intended through slot.
s3d.cut(plate, s3d.extrude("slot tool", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), ARM_THICKNESS + 2))
s3d.hole(plate, HOLE_DIAMETER, on=[(-ARM_LENGTH / 2 + HOLE_OFFSET, 0), (ARM_LENGTH / 2 - HOLE_OFFSET, 0)])
rib = s3d.extrude("rib", s3d.poly([(-RIB_LENGTH/2,-RIB_WIDTH/2),(RIB_LENGTH/2,-RIB_WIDTH/2),(RIB_LENGTH/2,RIB_WIDTH/2-RIB_CHAMFER),(RIB_LENGTH/2-RIB_CHAMFER,RIB_WIDTH/2),(-RIB_LENGTH/2+RIB_CHAMFER,RIB_WIDTH/2),(-RIB_LENGTH/2,RIB_WIDTH/2-RIB_CHAMFER)]), RIB_HEIGHT, on=s3d.Frame((0,0,ARM_THICKNESS)))
s3d.join(plate, rib)
s3d.fillet(plate, FILLET_RADIUS, edges="bottom")
s3d.pocket(plate, s3d.rect(ARM_LENGTH-2*POCKET_MARGIN, ARM_WIDTH-2*POCKET_MARGIN), depth=POCKET_DEPTH, on=plate.face("top"))