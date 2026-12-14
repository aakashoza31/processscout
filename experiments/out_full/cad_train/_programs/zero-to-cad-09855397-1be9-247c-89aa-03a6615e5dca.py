import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
BASE_FILLET = 2.0
RIM_HEIGHT = 6.0
RIM_OUTER_RADIUS = 40.0
RIM_INNER_RADIUS = 30.0
RIM_CHAMFER = 0.5
HOLE_RADIUS = 2.5
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 4.0
SLOT_LENGTH = 12.0
SLOT_WIDTH = 4.0
SLOT_DEPTH = RIM_HEIGHT

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=BASE_FILLET), BASE_THICKNESS)
rim = s3d.extrude("rim", s3d.polygon(6, RIM_OUTER_RADIUS), RIM_HEIGHT, on=base.face("top"))
s3d.join(base, rim)
inner = s3d.extrude("inner cutter", s3d.polygon(6, RIM_INNER_RADIUS), RIM_HEIGHT + BASE_THICKNESS, on=base.face("top"))
s3d.cut(base, inner)
pocket = s3d.at(s3d.box("pocket", POCKET_LENGTH, POCKET_WIDTH, POCKET_DEPTH), z=BASE_THICKNESS + RIM_HEIGHT - POCKET_DEPTH)
s3d.cut(base, pocket)
slot = s3d.box("slot cutter", SLOT_LENGTH, SLOT_WIDTH, SLOT_DEPTH + BASE_THICKNESS)
slots = s3d.at(slot, on=s3d.ring(6, RIM_OUTER_RADIUS - 2.0, start=30), z=BASE_THICKNESS - BASE_THICKNESS)
s3d.cut(base, slots)
s3d.hole(base, HOLE_RADIUS * 2, depth=BASE_THICKNESS + RIM_HEIGHT, on=s3d.ring(6, (RIM_OUTER_RADIUS + RIM_INNER_RADIUS) / 2))
s3d.chamfer(base, RIM_CHAMFER, angle=25)
