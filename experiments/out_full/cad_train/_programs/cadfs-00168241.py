import sand3d as s3d

WIDTH = 20.0
HEIGHT = 20.0
LENGTH = 420.0
CORNER_RADIUS = 1.0
BORE_DIAMETER = 4.2
SLOT_WIDTH = 1.4
SLOT_HEIGHT = 2.0
SLOT_SPACING = 6.0
OVERLAP = 0.2
CUT_LENGTH = LENGTH + 2.0
RELIEF_LENGTH = WIDTH * 0.55

body = s3d.extrude("Extrusion", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), LENGTH)
s3d.hole(body, BORE_DIAMETER)
side_cuts = s3d.at(s3d.box("Side relief", SLOT_WIDTH + OVERLAP, SLOT_HEIGHT, CUT_LENGTH), on=s3d.grid(2, 2, WIDTH - SLOT_WIDTH, SLOT_SPACING), z=-1)
s3d.cut(body, side_cuts)
end_cuts = s3d.at(s3d.box("Rib relief", RELIEF_LENGTH, SLOT_WIDTH + OVERLAP, CUT_LENGTH), on=s3d.grid(1, 2, 0, HEIGHT - SLOT_WIDTH), z=-1)
s3d.cut(body, end_cuts)