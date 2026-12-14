import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
THICKNESS = 8.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 45.0
SLOT_OFFSET_FROM_CENTER = -10.0
FILLET_RADIUS = 1.2
SENSOR_HOLE_DIA = 5.0
SENSOR_HOLE_DEPTH = 4.0
SENSOR_HOLE_OFFSET = 15.0
ETCH_TEXT = "LINK"
ETCH_HEIGHT = 4.0
ETCH_DEPTH = 0.5
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
RIB_SPACING = 20.0

arm = s3d.box("Arm", ARM_LENGTH, ARM_WIDTH, THICKNESS)
s3d.fillet(arm, FILLET_RADIUS, edges="all")
slot = s3d.at(s3d.box("Slot cutter", SLOT_LENGTH, SLOT_WIDTH, 2 * THICKNESS), x=SLOT_OFFSET_FROM_CENTER, z=-THICKNESS / 2)
s3d.cut(arm, slot)
text_tool = s3d.extrude("Etch cutter", s3d.text(ETCH_TEXT, ETCH_HEIGHT), ETCH_DEPTH + THICKNESS)
text_tool = s3d.at(text_tool, y=ARM_WIDTH / 4, z=-ETCH_DEPTH)
s3d.cut(arm, text_tool)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, THICKNESS), on=s3d.grid(3, 2, RIB_SPACING, ARM_WIDTH - RIB_THICKNESS))
s3d.join(arm, ribs)