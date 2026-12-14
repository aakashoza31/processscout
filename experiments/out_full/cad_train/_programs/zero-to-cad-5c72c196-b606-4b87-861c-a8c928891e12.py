import sand3d as s3d
BASE_WIDTH = 80.0
BASE_DEPTH = 50.0
BASE_HEIGHT = 4.0
BASE_CORNER_RADIUS = 3.0
CLIP_WIDTH = 30.0
CLIP_HEIGHT = 25.0
CLIP_THICKNESS = 3.0
CLIP_RADIUS = 4.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = 12.0
SLOT_SPACING = 8.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 8.0
HOLE_CHAMFER = 0.5
BASE_CHAMFER = 1.0
base = s3d.at(s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=BASE_CORNER_RADIUS), BASE_HEIGHT), y=0.75)
profile = s3d.poly([(0, -25.75), (30, -25.75), (30, -16.25), s3d.arc(center=(30, -13.25), r=4, start=-90, end=90), (30, -0.75), (0, -0.75)])
clip = s3d.extrude("Clip", profile, CLIP_THICKNESS, on=s3d.Frame((0, 0, BASE_HEIGHT)))
tool1 = s3d.at(s3d.extrude("Slot", s3d.rect(SLOT_WIDTH, SLOT_DEPTH), CLIP_THICKNESS), x=-SLOT_SPACING/2, y=-13.25, z=BASE_HEIGHT)
tool2 = s3d.at(s3d.extrude("Slot", s3d.rect(SLOT_WIDTH, SLOT_DEPTH), CLIP_THICKNESS), x=SLOT_SPACING/2, y=-13.25, z=BASE_HEIGHT)
clip = s3d.cut(clip, tool1, tool2)
s3d.hole(clip, HOLE_DIAMETER, on=(0, -11.5), depth=CLIP_THICKNESS)
s3d.join(base, clip)