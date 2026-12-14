import sand3d as s3d

FASTENER_THICKNESS = 12.0
CENTRAL_WIDTH = 20.0
ARM_LENGTH = 30.0
ARM_WIDTH = 10.0
PIN_DIAMETER = 8.0
PIN_HEIGHT = 15.0
SET_SCREW_DIAM = 3.0
SET_SCREW_RECESS = 2.0
FLEX_GAP = 1.0
CHAMFER_SIZE = 0.8
SLOT_LENGTH = ARM_WIDTH / 2
SLOT_HEIGHT = FASTENER_THICKNESS + 1

result = s3d.box("Fastener", CENTRAL_WIDTH, CENTRAL_WIDTH, FASTENER_THICKNESS)
arm_offset = CENTRAL_WIDTH / 2 + ARM_LENGTH / 2
arm_x = s3d.at(s3d.box("Arm", ARM_LENGTH, ARM_WIDTH, FASTENER_THICKNESS), x=arm_offset)
arm_y = s3d.at(s3d.box("Arm", ARM_WIDTH, ARM_LENGTH, FASTENER_THICKNESS), y=arm_offset)
s3d.join(result, [arm_x, s3d.transform(s3d.copy(arm_x), mirror="x"), arm_y, s3d.transform(s3d.copy(arm_y), mirror="y")])
s3d.chamfer(result, CHAMFER_SIZE, angle=1)
hole_offset = CENTRAL_WIDTH / 2 + ARM_LENGTH / 4
s3d.hole(result, SET_SCREW_DIAM, depth=SET_SCREW_RECESS, on=s3d.ring(4, hole_offset, start=0))
pin = s3d.at(s3d.cylinder("Central pin", PIN_DIAMETER, PIN_HEIGHT), z=FASTENER_THICKNESS)
s3d.join(result, pin)
slot_offset = CENTRAL_WIDTH / 2 + ARM_LENGTH / 2 - SLOT_LENGTH / 2
slot = s3d.at(s3d.box("Flex slot", FLEX_GAP, SLOT_LENGTH, SLOT_HEIGHT), x=slot_offset)
s3d.cut(result, [slot, s3d.transform(s3d.copy(slot), mirror="x"), s3d.transform(s3d.copy(slot), mirror="y"), s3d.transform(s3d.copy(slot), mirror="x", rz=90)])