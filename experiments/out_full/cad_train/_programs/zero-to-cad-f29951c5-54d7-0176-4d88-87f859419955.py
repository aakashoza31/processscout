import sand3d as s3d

OUTER_RADIUS = 45
PLATE_THICKNESS = 5
RIB_INNER_RADIUS = 20
RIB_OUTER_RADIUS = 30
RIB_HEIGHT = 3
HOLE_DIAMETER = 6.5
HOLE_CENTER_RADIUS = 35
NUM_HOLES = 6
TAB_LENGTH = 12
TAB_WIDTH = 8
TAB_FILLET_RADIUS = 1
TAB_OVERLAP = 0.5

base = s3d.cylinder("base", 2 * OUTER_RADIUS, PLATE_THICKNESS)
rib = s3d.at(s3d.tube("rib", 2 * RIB_OUTER_RADIUS, 2 * RIB_INNER_RADIUS, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, rib)

def tab():
    profile = s3d.rect(TAB_LENGTH, TAB_WIDTH, r=TAB_FILLET_RADIUS)
    return s3d.extrude("tab", profile, PLATE_THICKNESS)

tabs = s3d.at(tab(), on=s3d.ring(4, OUTER_RADIUS - TAB_OVERLAP + TAB_LENGTH / 2))
s3d.join(base, tabs)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(NUM_HOLES, HOLE_CENTER_RADIUS))