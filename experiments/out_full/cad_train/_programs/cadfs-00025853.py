import sand3d as s3d

PLATE_WIDTH = 63.5
PLATE_THICKNESS = 9.525
BOSS_RADIUS = 17.4879
BOSS_LENGTH = 42.0878
CENTRAL_BORE_RADIUS = 9.525
CENTRAL_COUNTERBORE_RADIUS = 12.7
CENTRAL_COUNTERBORE_DEPTH = 7.9502
HEX_BORE_RADIUS = 1.7272
HEX_BORE_DEPTH = 19.05
HEX_PITCH_RADIUS = 14.2875
SIDE_HOLE_RADIUS = 1.7272
SLOT_RADIUS = 3.429
SLOT_DEPTH = 6.35
SLOT_OUTER = 25.4
SLOT_INNER = 4.7625

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_WIDTH, PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_LENGTH), z=PLATE_THICKNESS)
s3d.hole(plate, CENTRAL_BORE_RADIUS * 2)
s3d.hole(plate, CENTRAL_COUNTERBORE_RADIUS * 2, depth=CENTRAL_COUNTERBORE_DEPTH, on=plate.face("bottom"))
s3d.hole(boss, CENTRAL_BORE_RADIUS * 2)
s3d.hole(boss, HEX_BORE_RADIUS * 2, depth=HEX_BORE_DEPTH + 0.2, on=s3d.ring(6, HEX_PITCH_RADIUS, start=90).move(z=PLATE_THICKNESS + BOSS_LENGTH))

slot_length = SLOT_OUTER - SLOT_INNER + SLOT_RADIUS * 2
slot_depth = SLOT_DEPTH + 0.2
slot_a = s3d.at(s3d.extrude("Front slot", s3d.slot(slot_length, SLOT_RADIUS * 2), slot_depth), x=-(SLOT_OUTER + SLOT_INNER) / 2, y=-SLOT_INNER)
slot_b = s3d.at(s3d.extrude("Front slot", s3d.slot(slot_length, SLOT_RADIUS * 2), slot_depth), x=(SLOT_OUTER + SLOT_INNER) / 2, y=SLOT_INNER)
slot_c = s3d.at(s3d.extrude("Front slot", s3d.slot(slot_length, SLOT_RADIUS * 2), slot_depth), x=-SLOT_INNER, y=(SLOT_OUTER + SLOT_INNER) / 2, rz=90)
slot_d = s3d.at(s3d.extrude("Front slot", s3d.slot(slot_length, SLOT_RADIUS * 2), slot_depth), x=SLOT_INNER, y=-(SLOT_OUTER + SLOT_INNER) / 2, rz=90)
s3d.cut(plate, slot_a, slot_b, slot_c, slot_d)
side_frames = [s3d.Frame((PLATE_WIDTH / 2 + 1, y, PLATE_THICKNESS / 2), normal=(1, 0, 0)) for y in (25.4, 8.4582, -8.4582, -25.4)]
s3d.hole(plate, SIDE_HOLE_RADIUS * 2, depth=PLATE_WIDTH + 2, on=side_frames)
s3d.chamfer(plate, 0.15, angle=30)
s3d.chamfer(boss, 0.15, angle=30)