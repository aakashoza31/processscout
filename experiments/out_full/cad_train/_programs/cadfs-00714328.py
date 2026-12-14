import sand3d as s3d

WIDTH = 1778
SPRING_HEIGHT = 1524
ARCH_RADIUS = 889
HOLE_RADIUS = 254
SLOT_LEFT = 254
SLOT_RIGHT = 1524
SLOT_BOTTOM = 381
SLOT_TOP = 762
THICKNESS = 254
OFFSET = 25.4

plate = s3d.extrude("Plate", s3d.poly([(0, 0), (WIDTH, 0), (WIDTH, SPRING_HEIGHT), s3d.arc(center=(ARCH_RADIUS, SPRING_HEIGHT), r=ARCH_RADIUS, start=0, end=180), (0, SPRING_HEIGHT)]), THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=(ARCH_RADIUS, SPRING_HEIGHT))
slot = s3d.extrude("slot tool", s3d.rect(SLOT_RIGHT - SLOT_LEFT, SLOT_TOP - SLOT_BOTTOM), THICKNESS + 2)
slot = s3d.at(slot, x=(SLOT_LEFT + SLOT_RIGHT) / 2, y=(SLOT_BOTTOM + SLOT_TOP) / 2, z=-1)
plate = s3d.cut(plate, slot)
plate = s3d.transform(plate, y=OFFSET + THICKNESS, rx=90)