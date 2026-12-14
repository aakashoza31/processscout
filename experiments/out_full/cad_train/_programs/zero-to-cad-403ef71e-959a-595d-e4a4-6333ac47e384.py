import sand3d as s3d
JAW_LENGTH = 80.0
JAW_WIDTH = 30.0
JAW_THICKNESS = 10.0
RIM_HEIGHT = 5.0
RIM_THICKNESS = 2.0
SET_SCREW_DIAMETER = 6.0
SET_SCREW_HEAD_DIAMETER = 12.0
COUNTERBORE_DEPTH = 4.0
CHAMFER_SIZE = 1.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 8.0
RIB_SPACING = 20.0
SLOT_WIDTH = 2.0
SLOT_LENGTH = 40.0
SET_SCREW_OFFSET = 15.0
base = s3d.extrude("Jaw base", s3d.rect(JAW_LENGTH, JAW_WIDTH), JAW_THICKNESS)
s3d.cut(base, s3d.at(s3d.extrude("Base opening", s3d.rect(JAW_LENGTH - 10, JAW_WIDTH - 10), JAW_THICKNESS + 0.2), z=-0.1))
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_THICKNESS, RIB_HEIGHT), JAW_THICKNESS), on=s3d.grid(2, 2, JAW_LENGTH - 2 * RIB_SPACING, JAW_WIDTH - RIB_THICKNESS))
s3d.join(base, ribs)
rim = s3d.extrude("Rim", s3d.rect(JAW_LENGTH, JAW_WIDTH), RIM_HEIGHT)
s3d.cut(rim, s3d.at(s3d.extrude("Rim opening", s3d.rect(JAW_LENGTH - 2 * RIM_THICKNESS, JAW_WIDTH - 2 * RIM_THICKNESS), RIM_HEIGHT + 0.2), z=-0.1))
s3d.chamfer(rim, CHAMFER_SIZE, edges="side", angle=45)
s3d.at(rim, z=JAW_THICKNESS)