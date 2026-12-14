import sand3d as s3d
LENGTH = 69
WIDTH = 66
DEPTH = 19.5
FILLET_RADIUS = 5.08
FILLET_SEGMENTS = 8

section = s3d.poly([(0, 0), (LENGTH, 0), (LENGTH, DEPTH - FILLET_RADIUS), s3d.arc(center=(LENGTH - FILLET_RADIUS, DEPTH - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90), (0, DEPTH)])
part = s3d.extrude("Part", section, WIDTH)
s3d.at(part, x=-LENGTH / 2, y=WIDTH / 2, rx=90)
