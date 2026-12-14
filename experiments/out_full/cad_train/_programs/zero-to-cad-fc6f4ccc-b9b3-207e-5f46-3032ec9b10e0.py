import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 40.0
PLATE_THICKNESS = 3.0
PLATE_CORNER_RADIUS = 4.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 10.0
RIB_SPACING = 8.0
RIB_COUNT = 5
CLIP_LENGTH = 30.0
CLIP_WIDTH = 12.0
CLIP_THICKNESS = 2.0
CLIP_GAP = 0.5
CLIP_INNER_RADIUS = 2.0
INSERT_HOLE_DIA = 5.0
INSERT_HOLE_DEPTH = 6.0
CHAMFER_SIZE = 0.8
FILLET_RADIUS = 1.2

plate = s3d.extrude("Part", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=PLATE_CORNER_RADIUS), PLATE_THICKNESS)
clip_profile = s3d.poly([
    (-CLIP_LENGTH / 2, -PLATE_THICKNESS / 2),
    (CLIP_LENGTH / 2 - CLIP_GAP, -PLATE_THICKNESS / 2),
    (CLIP_LENGTH / 2 - CLIP_GAP, CLIP_WIDTH / 2),
    s3d.arc(center=(CLIP_LENGTH / 2 - CLIP_GAP, CLIP_WIDTH / 2 + CLIP_INNER_RADIUS), r=CLIP_INNER_RADIUS, start=270, end=450),
    (-CLIP_LENGTH / 2, CLIP_WIDTH / 2 + CLIP_INNER_RADIUS * 2),
])
clip_tool = s3d.extrude("clip cutout", clip_profile, PLATE_THICKNESS + 0.2)
s3d.cut(plate, clip_tool)
rib_center_x = -PLATE_WIDTH / 2 + RIB_WIDTH / 2 + 2 + (RIB_COUNT - 1) * (RIB_WIDTH + RIB_SPACING) / 2
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, PLATE_THICKNESS), on=s3d.grid(RIB_COUNT, 1, RIB_WIDTH + RIB_SPACING).move(x=rib_center_x))
s3d.join(plate, ribs)
s3d.pocket(plate, s3d.circle(INSERT_HOLE_DIA), depth=0.5, on=plate.face("bottom"))