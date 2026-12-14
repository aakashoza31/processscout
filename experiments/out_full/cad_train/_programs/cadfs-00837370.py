import sand3d as s3d

WIDTH = 30.0
NECK_WIDTH = 18.0
HEIGHT = 135.0
THICKNESS = 1.5
SLOT_WIDTH = 12.0
SLOT_RADIUS = 1.0

body = s3d.extrude("strap", s3d.poly([
    (-WIDTH / 2, 67.5), (WIDTH / 2, 67.5),
    (WIDTH / 2, 44.5), (NECK_WIDTH / 2, 7.5),
    (NECK_WIDTH / 2, -7.5), (WIDTH / 2, -44.5),
    (WIDTH / 2, -67.5), (-WIDTH / 2, -67.5),
    (-WIDTH / 2, -44.5), (-NECK_WIDTH / 2, -7.5),
    (-NECK_WIDTH / 2, 7.5), (-WIDTH / 2, 44.5),
]), THICKNESS)
s3d.chamfer(body, 4.0, angle=1.0)

slot = s3d.extrude("slot", s3d.rect(SLOT_WIDTH, 10.0, r=SLOT_RADIUS), THICKNESS + 2)
s3d.at(slot, y=6.0, z=-1)
s3d.cut(body, slot)
slot = s3d.extrude("slot", s3d.rect(SLOT_WIDTH, 10.0, r=SLOT_RADIUS), THICKNESS + 2)
s3d.at(slot, y=-6.0, z=-1)
s3d.cut(body, slot)
slot = s3d.extrude("slot", s3d.rect(SLOT_WIDTH, 2.0, r=SLOT_RADIUS), THICKNESS + 2)
s3d.at(slot, y=-60.5, z=-1)
s3d.cut(body, slot)
slot = s3d.extrude("slot", s3d.rect(SLOT_WIDTH, 2.0, r=SLOT_RADIUS), THICKNESS + 2)
s3d.at(slot, y=60.5, z=-1)
s3d.cut(body, slot)