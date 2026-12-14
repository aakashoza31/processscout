import sand3d as s3d

CLIP_LENGTH = 80.0
CLIP_HEIGHT = 30.0
CLIP_THICKNESS = 5.0
WEB_THICKNESS = 4.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
RIB_SPACING = 5.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 6.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.8
SLOT_FLOOR = 0.1
RIB_OVERLAP = CLIP_THICKNESS / 100.0

base = s3d.extrude("ClipBase", s3d.rect(CLIP_LENGTH, CLIP_HEIGHT, r=FILLET_RADIUS), CLIP_THICKNESS)
s3d.pocket(base, s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=FILLET_RADIUS), depth=CLIP_THICKNESS - SLOT_FLOOR, on=base.face("top"))
rib_count = int((CLIP_LENGTH - 2 * RIB_SPACING) // (RIB_THICKNESS + RIB_SPACING))
rib_pitch = RIB_THICKNESS + RIB_SPACING
rib_start_x = -CLIP_LENGTH / 2 + RIB_SPACING + RIB_THICKNESS / 2
rib_center_x = rib_start_x + (rib_count - 1) * rib_pitch / 2
rib_y = -CLIP_HEIGHT / 2 - WEB_THICKNESS / 2 + RIB_OVERLAP
rib = s3d.box("Rib", RIB_THICKNESS, WEB_THICKNESS + RIB_OVERLAP, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(rib_count, 1, rib_pitch).move(x=rib_center_x, y=rib_y, z=CLIP_THICKNESS / 2 - RIB_HEIGHT / 2))
s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=30)
