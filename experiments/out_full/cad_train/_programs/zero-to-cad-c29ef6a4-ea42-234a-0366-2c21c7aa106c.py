import sand3d as s3d
BRACKET_LENGTH = 80.0
BRACKET_HEIGHT = 30.0
BRACKET_THICKNESS = 5.0
CHANNEL_DEPTH = 15.0
TAB_WIDTH = 8.0
TAB_HEIGHT = 15.0
TAB_LENGTH = 25.0
MOUNT_HOLE_DIA = 4.0
HOLE_SPACING = 20.0
CHAMFER_SIZE = 0.5
SLOT_WIDTH = 8.0
SLOT_DEPTH = 2.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = BRACKET_HEIGHT - 2 * BRACKET_THICKNESS

channel = s3d.extrude("Bracket", s3d.poly([(-6, -15), (-1, -15), (14, -10), (14, 10), (-1, 15), (-6, 15)]), BRACKET_LENGTH)
tab = s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, TAB_LENGTH)
tab = s3d.at(tab, x=-10, y=0, z=(BRACKET_LENGTH - TAB_LENGTH) / 2)
tab = s3d.chamfer(tab, CHAMFER_SIZE, edges="all")
s3d.join(channel, tab)
rib = s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, BRACKET_LENGTH)
rib = s3d.at(rib, x=-1, y=0)
s3d.join(channel, rib)
slot = s3d.box("Slot cutter", SLOT_DEPTH + CHAMFER_SIZE, SLOT_WIDTH, SLOT_WIDTH)
slot = s3d.at(slot, x=13.25, y=0, z=BRACKET_LENGTH / 2)
s3d.cut(channel, slot)