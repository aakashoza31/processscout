import sand3d as s3d
import math

STRAP_LENGTH = 80.0
STRAP_WIDTH = 20.0
STRAP_THICKNESS = 5.0
TAB_EXTENSION = 15.0
LOBE_RADIUS = 6.0
LOBE_PROTRUSION = 8.0
MOUNTING_HOLE_POSITION = 40.0
MOUNTING_HOLE_DIAMETER = 6.0
CHAMFER_DISTANCE = 1.5

strap_total_length = STRAP_LENGTH + TAB_EXTENSION
strap = s3d.box("strap_and_tab", strap_total_length, STRAP_WIDTH, STRAP_THICKNESS)
for x in (-20.0, 20.0):
    base_x = x
    straight = s3d.transform(s3d.cylinder("lobe", 2 * LOBE_RADIUS, LOBE_PROTRUSION - CHAMFER_DISTANCE), x=base_x, y=STRAP_WIDTH / 2, z=STRAP_THICKNESS / 2, rx=-90)
    tip = s3d.transform(s3d.cone("lobe_tip", 2 * LOBE_RADIUS, CHAMFER_DISTANCE, d2=2 * (LOBE_RADIUS - CHAMFER_DISTANCE)), x=base_x, y=STRAP_WIDTH / 2 + LOBE_PROTRUSION - CHAMFER_DISTANCE, z=STRAP_THICKNESS / 2, rx=-90)
    s3d.join(strap, straight, tip)
s3d.hole(strap, MOUNTING_HOLE_DIAMETER, on=(-7.5, 0))