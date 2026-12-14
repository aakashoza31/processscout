import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
GUSSET_HEIGHT = 8.0
GUSSET_THICKNESS = 3.0
GUSSET_SPACING = 12.0
FILLET_RADIUS = 2.0
INTERSECTION_DEPTH = 0.5


def gusset(x, y, angle):
    rib = s3d.extrude("gusset", s3d.poly([(0, 0), (GUSSET_THICKNESS, 0), (0, GUSSET_HEIGHT)]), GUSSET_HEIGHT + INTERSECTION_DEPTH)
    return s3d.at(rib, x=x, y=y, z=PLATE_THICKNESS - INTERSECTION_DEPTH, rz=angle)

base = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS)

spacing_total = GUSSET_SPACING + GUSSET_THICKNESS
num_top = int((PLATE_LENGTH - 2 * GUSSET_SPACING) // spacing_total) + 1
num_right = int((PLATE_WIDTH - 2 * GUSSET_SPACING) // spacing_total) + 1
ribs = []
for i in range(num_top):
    x = -PLATE_LENGTH / 2 + GUSSET_SPACING + i * spacing_total
    ribs.append(gusset(x, PLATE_WIDTH / 2, 180))
    ribs.append(gusset(x, -PLATE_WIDTH / 2, 0))
for i in range(num_right):
    y = -PLATE_WIDTH / 2 + GUSSET_SPACING + i * spacing_total
    ribs.append(gusset(PLATE_LENGTH / 2, y, -90))
    ribs.append(gusset(-PLATE_LENGTH / 2, y, 90))
s3d.join(base, ribs)