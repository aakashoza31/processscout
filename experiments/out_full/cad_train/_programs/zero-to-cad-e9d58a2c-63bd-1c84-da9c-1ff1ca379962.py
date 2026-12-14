import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
SLOT_WIDTH = 6.0
SLOT_DEPTH = 8.0
SLOT_CENTER_OFFSET = 30.0
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 12.0
HOLE_OFFSET = 15.0
RIB_WIDTH = 8.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0
RIB_SPACING = 15.0
RIB_COUNT = 5

arm = s3d.extrude("Lever", s3d.poly([
    (-39, -10), (39, -10), (40, -9), (40, 9),
    (39, 10), (-39, 10), (-40, 9), (-40, -9),
]), ARM_THICKNESS)
slot = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_DEPTH + ARM_THICKNESS, ARM_THICKNESS), x=-ARM_LENGTH / 2 + SLOT_CENTER_OFFSET, y=ARM_WIDTH / 2 - SLOT_DEPTH + ARM_THICKNESS / 2)
arm = s3d.cut(arm, slot)
s3d.hole(arm, HOLE_DIAMETER, on=[(-25, 0), (-13, 0), (-1, 0), (11, 0), (23, 0)])
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(RIB_COUNT, 1, RIB_SPACING), z=ARM_THICKNESS)
arm = s3d.join(arm, ribs)