import sand3d as s3d

CLIP_OVERALL_WIDTH = 80.0
CLIP_OVERALL_HEIGHT = 40.0
CLIP_THICKNESS = 5.0
CLIP_WALL_THICKNESS = 2.0
INNER_FILLET_RADIUS = 3.0
RELIEF_SLOT_WIDTH = 12.0
RELIEF_SLOT_LENGTH = 25.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET_Y = 15.0
RIB_PROTRUSION = 2.0
RIB_WIDTH = 2.0
RIB_LENGTH = 20.0
RIB_SPACING = 25.0
CHAMFER_DISTANCE = 1.0

base = s3d.extrude("clip", s3d.poly([
    (-38, -20), (38, -20), (38, 17),
    s3d.arc(center=(35, 17), r=3, start=0, end=90),
    ( -35, 20),
    s3d.arc(center=(-35, 17), r=3, start=90, end=180),
    (-38, -20),
]), CLIP_THICKNESS)
s3d.pocket(base, s3d.rect(RELIEF_SLOT_WIDTH, RELIEF_SLOT_LENGTH), depth=CLIP_THICKNESS + 1,
           on=s3d.Frame((-39, 0, CLIP_THICKNESS)))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=[(39, MOUNT_HOLE_OFFSET_Y)])
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_PROTRUSION),
              on=[s3d.Frame((-25.5, 0, CLIP_THICKNESS)), s3d.Frame((-0.5, 0, CLIP_THICKNESS)), s3d.Frame((24.5, 0, CLIP_THICKNESS))])
s3d.join(base, ribs)