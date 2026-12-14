import sand3d as s3d
import math

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 5.0
GROOVE_WIDTH = 12.0
GROOVE_DEPTH = 2.0
CHAMFER_DIST = 2.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
HOLE_OFFSET = 10.0
CSK_DIAMETER = 8.0
CSK_ANGLE = 60.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 10.0
SLOT_LENGTH = 15.0
SLOT_WIDTH = 5.0
SLOT_OFFSET = 25.0

plate = s3d.box("Plate", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
s3d.hole(plate, 15.0)
groove_profile = s3d.poly([(-ARM_LENGTH / 2, -GROOVE_WIDTH / 2), (ARM_LENGTH / 2, -GROOVE_WIDTH / 2), (ARM_LENGTH / 2, 0), (ARM_LENGTH / 2, GROOVE_WIDTH / 2), (-ARM_LENGTH / 2, GROOVE_WIDTH / 2), (-ARM_LENGTH / 2, 0)])
groove = s3d.extrude("Groove", groove_profile, GROOVE_DEPTH)
s3d.cut(plate, s3d.at(groove, z=ARM_THICKNESS - GROOVE_DEPTH))
s3d.hole(plate, HOLE_DIAMETER, on=[s3d.Frame((-ARM_LENGTH / 2 + HOLE_OFFSET, -HOLE_SPACING / 2, 0)), s3d.Frame((-ARM_LENGTH / 2 + HOLE_OFFSET, HOLE_SPACING / 2, 0))], csk=(CSK_DIAMETER, CSK_ANGLE))
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, ARM_LENGTH, RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.join(plate, rib)
slot_x = -ARM_LENGTH / 2 + SLOT_OFFSET
slot = s3d.at(s3d.box("Slot", SLOT_WIDTH, SLOT_LENGTH, ARM_THICKNESS + 2), x=slot_x, z=-RIB_HEIGHT)
s3d.cut(plate, slot)
s3d.chamfer(plate, CHAMFER_DIST, edges="side")