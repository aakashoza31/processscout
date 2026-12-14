import sand3d as s3d

LENGTH = 711.2
WIDTH = 444.5
HEIGHT = 215.9
RAIL = 25.4
INNER_LENGTH = LENGTH - 2 * RAIL
INNER_WIDTH = WIDTH - 2 * RAIL
OPENING_HEIGHT = HEIGHT - 2 * RAIL
MEMBER_X0 = 203.2
MEMBER_X1 = 228.6
MEMBER_WIDTH = MEMBER_X1 - MEMBER_X0

frame = s3d.at(s3d.box("frame", LENGTH, RAIL, RAIL), y=-WIDTH / 2 + RAIL / 2)
s3d.join(frame, s3d.at(s3d.box("rail", LENGTH, RAIL, RAIL), y=WIDTH / 2 - RAIL / 2))
for z in (0, HEIGHT - RAIL):
    for x in (-LENGTH / 2 + RAIL / 2, LENGTH / 2 - RAIL / 2):
        s3d.join(frame, s3d.at(s3d.box("end rail", RAIL, INNER_WIDTH, RAIL), x=x, y=0, z=z))
    for y in (-WIDTH / 2 + RAIL / 2, WIDTH / 2 - RAIL / 2):
        s3d.join(frame, s3d.at(s3d.box("long rail", LENGTH, RAIL, RAIL), y=y, z=z))
for x in (-LENGTH / 2 + RAIL / 2, LENGTH / 2 - RAIL / 2):
    for y in (-WIDTH / 2 + RAIL / 2, WIDTH / 2 - RAIL / 2):
        s3d.join(frame, s3d.at(s3d.box("corner post", RAIL, RAIL, OPENING_HEIGHT), x=x, y=y, z=RAIL))
member_x = (MEMBER_X0 + MEMBER_X1) / 2 - LENGTH / 2
s3d.join(frame, s3d.at(s3d.box("transverse member", MEMBER_WIDTH, INNER_WIDTH, HEIGHT), x=member_x))
for y in (-WIDTH / 2 + RAIL / 2, WIDTH / 2 - RAIL / 2):
    s3d.join(frame, s3d.at(s3d.box("intermediate post", MEMBER_WIDTH, RAIL, OPENING_HEIGHT), x=member_x, y=y, z=RAIL))