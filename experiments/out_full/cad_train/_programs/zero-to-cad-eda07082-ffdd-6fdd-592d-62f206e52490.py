import sand3d as s3d

WIDTH_TOP = 70.0
HEIGHT_WEB = 40.0
THICKNESS_WEB = 6.0
THICKNESS_FLANGE = 8.0
LENGTH = 80.0
RIB_WIDTH = 30.0
RIB_HEIGHT = 4.0
RIB_FILLET_RADIUS = 0.3
HOLE_DIAMETER = 8.0
HOLE_SPACING = 40.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 6.0
SLOT_DEPTH = THICKNESS_FLANGE / 2.0

profile = s3d.poly([
    (-THICKNESS_WEB / 2, 0),
    (-THICKNESS_WEB / 2, HEIGHT_WEB),
    (-WIDTH_TOP / 2, HEIGHT_WEB + THICKNESS_FLANGE),
    (WIDTH_TOP / 2, HEIGHT_WEB + THICKNESS_FLANGE),
    (THICKNESS_WEB / 2, HEIGHT_WEB),
    (THICKNESS_WEB / 2, 0),
])
part = s3d.extrude("Part", profile, LENGTH)
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, LENGTH)
rib = s3d.at(rib, y=HEIGHT_WEB + THICKNESS_FLANGE + RIB_HEIGHT / 2)
s3d.fillet(rib, RIB_FILLET_RADIUS)
s3d.join(part, rib)

hole_frame = s3d.Frame(((WIDTH_TOP / 2 + THICKNESS_WEB / 2) / 2, HEIGHT_WEB + THICKNESS_FLANGE / 2, LENGTH / 2), normal=(1, 4, 0))
hole_frames = s3d.grid(1, 2, 0, HOLE_SPACING, on=hole_frame)
s3d.hole(part, HOLE_DIAMETER, on=hole_frames)

slot = s3d.box("slot_tool", SLOT_WIDTH, SLOT_DEPTH, SLOT_LENGTH)
slot = s3d.at(slot, y=HEIGHT_WEB + THICKNESS_FLANGE + RIB_HEIGHT - SLOT_DEPTH / 2)
s3d.cut(part, slot)