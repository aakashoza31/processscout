import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 40.0
PLATE_THICKNESS = 6.0
SPLIT_GAP = 2.0
LEAF_LENGTH = (PLATE_LENGTH - SPLIT_GAP) / 2.0
PIN_RADIUS = 3.0
PIN_EXTENSION = 2.0
PIN_LENGTH = PLATE_THICKNESS + 2 * PIN_EXTENSION
RIB_WIDTH = PLATE_WIDTH * 0.6
RIB_THICKNESS = PLATE_THICKNESS / 2.0
RIB_HEIGHT = 2.0
SPLIT_EDGE_FILLET = 0.5


def leaf(x):
    return s3d.at(s3d.extrude("leaf", s3d.rect(LEAF_LENGTH, PLATE_WIDTH, r=SPLIT_EDGE_FILLET), PLATE_THICKNESS), x=x, z=PIN_EXTENSION)


left = leaf(-(SPLIT_GAP / 2.0 + LEAF_LENGTH / 2.0))
right = leaf(SPLIT_GAP / 2.0 + LEAF_LENGTH / 2.0)
pin = s3d.at(s3d.cylinder("pin", 2 * PIN_RADIUS, PIN_LENGTH), z=0)
base = s3d.join(left, right, pin)
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS, r=SPLIT_EDGE_FILLET), RIB_HEIGHT), on=s3d.grid(3, 1, LEAF_LENGTH / 2.0), z=PIN_EXTENSION + PLATE_THICKNESS)
s3d.join(base, ribs)