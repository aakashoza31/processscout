import sand3d as s3d
import math

JAW_LENGTH = 60
JAW_WIDTH = 30
JAW_THICKNESS = 6
EXTENSION_LENGTH = 30
EXTENSION_WIDTH = 20
SIDE_SLOT_WIDTH = 4
SIDE_SLOT_DEPTH = 25
SLOT_OFFSET_FROM_CENTER = 0
SET_SCREW_DIA = 4
SET_SCREW_HEAD_DIA = 8
SET_SCREW_HEAD_ANGLE = 90
CHAMFER_SIZE = 1

body = s3d.loft("Tapered jaw",
    s3d.at(s3d.rect(JAW_LENGTH, JAW_THICKNESS), z=0),
    s3d.at(s3d.rect(EXTENSION_WIDTH, JAW_THICKNESS), z=EXTENSION_LENGTH))
rib = s3d.at(s3d.box("rib", JAW_LENGTH * 0.6, JAW_THICKNESS * 0.2, CHAMFER_SIZE), z=-CHAMFER_SIZE)
s3d.join(body, rib)
slot = s3d.at(s3d.box("slot_tool", SIDE_SLOT_WIDTH, JAW_THICKNESS * 0.8 + JAW_THICKNESS, SIDE_SLOT_DEPTH), y=JAW_THICKNESS / 2 - (JAW_THICKNESS * 0.8) / 2, z=EXTENSION_LENGTH / 2)
s3d.cut(body, slot)
screw_hole = s3d.at(s3d.cylinder("screw_hole_tool", SET_SCREW_HEAD_DIA, JAW_THICKNESS + 2 * CHAMFER_SIZE), x=SLOT_OFFSET_FROM_CENTER, y=0, z=EXTENSION_LENGTH / 2, rx=90)
s3d.cut(body, screw_hole)
countersink_diameter = (SET_SCREW_HEAD_DIA / 2) / math.tan(math.radians(SET_SCREW_HEAD_ANGLE / 2))
sink_depth = (countersink_diameter / 2) / math.tan(math.radians(SET_SCREW_HEAD_ANGLE / 2))
sink = s3d.at(s3d.cone("sink_tool", countersink_diameter, sink_depth), x=SLOT_OFFSET_FROM_CENTER, y=JAW_THICKNESS / 2 - sink_depth / 2, z=EXTENSION_LENGTH / 2, rx=90)
s3d.cut(body, sink)