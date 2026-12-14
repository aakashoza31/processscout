import sand3d as s3d
import math
ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 10.0
ANGLE_DEG = 45.0
PIN_DIAMETER = 6.0
SLOT_LENGTH = 25.0
SLOT_WIDTH = 8.0
SLOT_OFFSET = 20.0
CHAMFER = 1.0
angle = math.radians(ANGLE_DEG)
vertical = (0, -math.sin(angle), math.cos(angle))
normal = (0, math.cos(angle), math.sin(angle))
back_frame = s3d.Frame((0, 0, 0), normal=normal, up=vertical)
front_frame = s3d.Frame((0, ARM_LENGTH, 0), normal=normal, up=vertical)
section = s3d.rect(ARM_WIDTH, ARM_THICKNESS)
part = s3d.loft("SwingArmMount", s3d.at(section, on=back_frame), s3d.at(section, on=front_frame))
s3d.chamfer(part, CHAMFER, angle=10)
s3d.hole(part, PIN_DIAMETER, on=front_frame)
slot = s3d.box("slot cutter", SLOT_LENGTH, SLOT_WIDTH, ARM_THICKNESS + 2 * CHAMFER)
slot = s3d.at(slot, x=SLOT_OFFSET, y=ARM_LENGTH / 2, z=ARM_THICKNESS / 2)
s3d.cut(part, slot, s3d.at(s3d.copy(slot), z=-ARM_THICKNESS / 2))