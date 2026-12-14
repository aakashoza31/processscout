import sand3d as s3d
import math

ARM_LENGTH = 40.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 8.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 10.0
SET_SCREW_DIAMETER = 4.0
SET_SCREW_HEAD_DIAMETER = 7.0
SET_SCREW_HEAD_DEPTH = 2.5
EDGE_CHAMFER = 0.8
HOLE_CHAMFER = 0.5
SLOT_WIDTH = 6.0
SLOT_LENGTH = 15.0

CROSS_SPAN = ARM_LENGTH * 2 + ARM_WIDTH
SLOT_DEPTH = ARM_THICKNESS / 2
OFFSET = ARM_LENGTH / 2 + ARM_WIDTH / 2

horizontal = s3d.extrude("horizontal", s3d.rect(CROSS_SPAN, ARM_WIDTH), ARM_THICKNESS)
vertical = s3d.extrude("vertical", s3d.rect(ARM_WIDTH, CROSS_SPAN), ARM_THICKNESS)
base = s3d.join(horizontal, vertical)
s3d.chamfer(base, EDGE_CHAMFER, edges="side")
rib = s3d.at(s3d.box("rib", RIB_WIDTH, ARM_WIDTH, RIB_HEIGHT), z=ARM_THICKNESS)
s3d.join(base, rib)
slot_tool = s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, SLOT_DEPTH)
s3d.cut(base, s3d.at(slot_tool, on=s3d.ring(4, ARM_LENGTH / 2), z=ARM_THICKNESS / 2))
s3d.hole(base, SET_SCREW_DIAMETER, depth=ARM_THICKNESS + 2.0, on=s3d.ring(4, OFFSET), cbore=(SET_SCREW_HEAD_DIAMETER, SET_SCREW_HEAD_DEPTH))
s3d.chamfer(base, HOLE_CHAMFER, angle=70.0)
