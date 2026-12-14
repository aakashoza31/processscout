import sand3d as s3d
JAW_LENGTH = 70
JAW_WIDTH = 20
JAW_THICK = 10
FRONT_FILLET_RADIUS = 4
RIB_HEIGHT = 4
RIB_WIDTH = 3
RIB_SPACING = 8
RIB_COUNT = 3
HOLE_DIAMETER = 4.2
HOLE_SPACING = 12
HOLE_START_OFFSET = 15
CHAMFER_DIST = 0.8

section = s3d.poly([
    (-JAW_WIDTH / 2, 0),
    (JAW_WIDTH / 2, 0),
    (JAW_WIDTH / 2, JAW_THICK - FRONT_FILLET_RADIUS),
    s3d.arc(center=(JAW_WIDTH / 2 - FRONT_FILLET_RADIUS, JAW_THICK - FRONT_FILLET_RADIUS), r=FRONT_FILLET_RADIUS, start=0, end=90),
    (-JAW_WIDTH / 2 + FRONT_FILLET_RADIUS, JAW_THICK),
    s3d.arc(center=(-JAW_WIDTH / 2 + FRONT_FILLET_RADIUS, JAW_THICK - FRONT_FILLET_RADIUS), r=FRONT_FILLET_RADIUS, start=90, end=180),
])
base = s3d.extrude("jaw_base", section, JAW_LENGTH, on=s3d.Frame((0, -JAW_LENGTH / 2, RIB_HEIGHT), normal=(0, 1, 0), up=(0, 0, 1)))
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_HEIGHT), on=s3d.grid(RIB_COUNT, 1, RIB_SPACING), z=0)
s3d.join(base, ribs)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(1, 5, 0, HOLE_SPACING).move(y=HOLE_START_OFFSET + 2 * HOLE_SPACING))
s3d.chamfer(base, CHAMFER_DIST, angle=5)