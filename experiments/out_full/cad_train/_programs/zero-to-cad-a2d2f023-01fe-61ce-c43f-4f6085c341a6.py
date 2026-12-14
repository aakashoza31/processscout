import sand3d as s3d

JAW_LENGTH = 80.0
JAW_WIDTH = 30.0
JAW_THICKNESS = 8.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 40.0
SLOT_DEPTH = 6.0
SLOT_OFFSET_X = -15.0
CHAMFER_SIZE = 2.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 30.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
RIB_OFFSET = 10.0

jaw = s3d.extrude("jaw", s3d.rect(JAW_LENGTH, JAW_WIDTH), JAW_THICKNESS)
inner_tool = s3d.extrude("inner tool", s3d.rect(JAW_LENGTH - 20.0, JAW_WIDTH - 20.0), JAW_THICKNESS + CHAMFER_SIZE + JAW_THICKNESS)
s3d.at(inner_tool, z=-JAW_THICKNESS/2)
s3d.cut(jaw, inner_tool)
s3d.chamfer(jaw, CHAMFER_SIZE, angle=1.0)
s3d.pocket(jaw, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=SLOT_DEPTH + CHAMFER_SIZE + JAW_THICKNESS, on=s3d.Frame((SLOT_OFFSET_X, 0, JAW_THICKNESS)))
rib = s3d.box("rib", JAW_LENGTH - 2 * RIB_OFFSET, RIB_WIDTH, RIB_HEIGHT)
s3d.at(rib, z=-RIB_HEIGHT)
s3d.join(jaw, rib)