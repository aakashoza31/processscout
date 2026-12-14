import sand3d as s3d
OUTER_RADIUS = 20.0
BODY_HEIGHT = 30.0
PAD_RADIUS = 8.0
PAD_HEIGHT = 4.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 12.0
SLOT_OFFSET = 12.0
SLOT_FILLET = 0.8
BASE_FILLET = 1.0

profile = s3d.poly([(0, 0), (OUTER_RADIUS, 0), (OUTER_RADIUS, BODY_HEIGHT - BASE_FILLET), s3d.arc(center=(OUTER_RADIUS - BASE_FILLET, BODY_HEIGHT - BASE_FILLET), r=BASE_FILLET, start=0, end=90), (0, BODY_HEIGHT)])
body = s3d.revolve("Body", profile)
slot = s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT, r=SLOT_FILLET), BODY_HEIGHT + 2 * BASE_FILLET)
slot = s3d.at(slot, x=SLOT_OFFSET, y=BODY_HEIGHT / 2, z=-BASE_FILLET)
slot_mirror = s3d.transform(s3d.copy(slot), mirror="x")
s3d.cut(body, slot, slot_mirror)