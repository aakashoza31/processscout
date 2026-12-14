import sand3d as s3d

WIDTH = 37.0
HEIGHT = 40.9
THICKNESS = 5.0
TAB_WIDTH = 31.7
TAB_HEIGHT = 4.0
OPENING_WIDTH = 17.1
OPENING_HEIGHT = 17.1
ARC_RADIUS = 3.5
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 1.5

plate = s3d.extrude("plate", s3d.rect(WIDTH, HEIGHT - TAB_HEIGHT), THICKNESS)
tab = s3d.extrude("tab", s3d.rect(TAB_WIDTH, TAB_HEIGHT), THICKNESS)
s3d.join(plate, s3d.at(tab, y=(HEIGHT - TAB_HEIGHT) / 2), s3d.at(s3d.copy(tab), y=-(HEIGHT - TAB_HEIGHT) / 2))
opening = s3d.extrude("opening tool", s3d.poly([
    (-OPENING_WIDTH / 2, OPENING_HEIGHT / 2), (OPENING_WIDTH / 2, OPENING_HEIGHT / 2),
    (OPENING_WIDTH / 2, ARC_RADIUS),
    s3d.arc(center=(OPENING_WIDTH / 2, 0), r=ARC_RADIUS, start=90, end=-90),
    (OPENING_WIDTH / 2, -OPENING_HEIGHT / 2), (-OPENING_WIDTH / 2, -OPENING_HEIGHT / 2),
    (-OPENING_WIDTH / 2, -ARC_RADIUS),
    s3d.arc(center=(-OPENING_WIDTH / 2, 0), r=ARC_RADIUS, start=-90, end=-270),
]), THICKNESS)
s3d.cut(plate, opening)
slots = s3d.extrude("slot tool", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), THICKNESS)
slot_copies = s3d.at(slots, on=s3d.grid(2, 1, 17.7).move(y=16.17))
s3d.cut(plate, slot_copies, s3d.at(s3d.extrude("bottom slot", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), THICKNESS), y=-19.2))