import sand3d as s3d
LENGTH = 80.0
WEB_HEIGHT = 50.0
WEB_THICK = 8.0
FLANGE_THICK = 10.0
FLANGE_LEN = 30.0
COUNTERBORE_DIA = 12.0
THROUGH_HOLE_DIA = 6.0
COUNTERBORE_DEPTH = 5.0
FILLET_RADIUS = 2.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 12.0
RIB_SPACING = 15.0
RIB_DEPTH = WEB_THICK - 1.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 20.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 30.0
CHAMFER_SIZE = 0.5

channel = s3d.extrude("Channel", s3d.poly([(0, 0), (FLANGE_LEN, 0), (FLANGE_LEN, FLANGE_THICK), (FLANGE_LEN + WEB_THICK, FLANGE_THICK), (FLANGE_LEN + WEB_THICK, WEB_HEIGHT - FLANGE_THICK), (FLANGE_LEN, WEB_HEIGHT - FLANGE_THICK), (FLANGE_LEN, WEB_HEIGHT), (0, WEB_HEIGHT)]), LENGTH)
channel = s3d.at(channel, x=-(FLANGE_LEN + WEB_THICK) / 2, y=-WEB_HEIGHT / 2)

through = s3d.at(s3d.cylinder("ThroughTool", THROUGH_HOLE_DIA, FLANGE_LEN + 2.0), x=-(FLANGE_LEN + WEB_THICK) / 2 - 1, y=FLANGE_THICK / 2 - WEB_HEIGHT / 2, z=LENGTH / 2, ry=90)
channel = s3d.cut(channel, through)
bore = s3d.at(s3d.cylinder("BoreTool", COUNTERBORE_DIA, COUNTERBORE_DEPTH), x=-(FLANGE_LEN + WEB_THICK) / 2, y=FLANGE_THICK / 2 - WEB_HEIGHT / 2, z=LENGTH / 2, ry=90)
channel = s3d.cut(channel, bore)

mount_frames = [s3d.Frame((FLANGE_LEN + WEB_THICK / 2 - (FLANGE_LEN + WEB_THICK) / 2, 0, LENGTH / 2 - MOUNT_HOLE_SPACING / 2), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((FLANGE_LEN + WEB_THICK / 2 - (FLANGE_LEN + WEB_THICK) / 2, 0, LENGTH / 2 + MOUNT_HOLE_SPACING / 2), normal=(1, 0, 0), up=(0, 0, 1))]
s3d.hole(channel, MOUNT_HOLE_DIA, depth=WEB_THICK + 2.0, on=mount_frames)

rib_count = int(LENGTH / RIB_SPACING) + 1
rib_frames = [s3d.Frame((FLANGE_LEN + WEB_THICK - RIB_DEPTH / 2 - (FLANGE_LEN + WEB_THICK) / 2, 0, (LENGTH - (rib_count - 1) * RIB_SPACING) / 2 + i * RIB_SPACING)) for i in range(rib_count)]
rib_tool = s3d.at(s3d.box("RibRecess", RIB_DEPTH + 1.0, RIB_WIDTH, RIB_HEIGHT), on=rib_frames)
channel = s3d.cut(channel, rib_tool)

slot = s3d.at(s3d.box("Slot", SLOT_WIDTH, FLANGE_THICK + 2.0, SLOT_LENGTH), x=-(FLANGE_LEN + WEB_THICK) / 2 + FLANGE_LEN / 2, y=FLANGE_THICK / 2 - WEB_HEIGHT / 2, z=LENGTH / 2)
channel = s3d.cut(channel, slot)
s3d.chamfer(channel, CHAMFER_SIZE, edges="top bottom", angle=30)