import sand3d as s3d
BRACKET_WIDTH = 60.0
BRACKET_HEIGHT = 40.0
BRACKET_THICKNESS = 6.0
RIB_THICKNESS = 4.0
RIB_SPACING = 8.0
RIB_LENGTH = 12.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 8.0
MOUNT_HOLE_DIA = 5.0
MOUNT_EDGE_OFFSET = 10.0
CHAMFER_SIZE = 0.8
base = s3d.box("Bracket", BRACKET_WIDTH, BRACKET_HEIGHT, BRACKET_THICKNESS)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_LENGTH, RIB_LENGTH), on=s3d.grid(3, 1, RIB_THICKNESS + RIB_SPACING), z=BRACKET_THICKNESS)
s3d.join(base, ribs)
slot_frame = s3d.Frame((0, BRACKET_HEIGHT / 2, BRACKET_THICKNESS / 2), normal=(0, -1, 0))
slot_tool = s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BRACKET_THICKNESS, on=slot_frame)
s3d.cut(base, slot_tool)
bore_frame = s3d.Frame((-BRACKET_WIDTH / 2, 0, BRACKET_THICKNESS / 2), normal=(1, 0, 0))
s3d.hole(base, MOUNT_HOLE_DIA, on=bore_frame)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")