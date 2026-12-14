import sand3d as s3d

LEAF_LENGTH = 80
LEAF_WIDTH = 30
LEAF_THICKNESS = 5
EDGE_FILLET = 2
CHAMFER_DIST = 0.5
HOLE_DIAMETER = 2
HOLE_DEPTH = 3
HOLE_COUNT = 6
HOLE_MARGIN = 10
NOTCH_WIDTH = 5
NOTCH_DEPTH = LEAF_THICKNESS / 2
RIB_WIDTH = 4
RIB_HEIGHT = LEAF_THICKNESS * 0.6
RIB_INSET = 10
SLOT_WIDTH = 6
SLOT_DEPTH = LEAF_THICKNESS * 0.8
COUNTERSINK_DIAMETER = 4
COUNTERSINK_DEPTH = LEAF_THICKNESS * 0.7
HINGE_PIN_DIAMETER = 6
HINGE_PIN_DEPTH = LEAF_THICKNESS

plate = s3d.extrude("plate", s3d.poly([(-40, -15), (40, -15), (40, 13), s3d.arc(center=(38, 13), r=2, start=0, end=90), (-38, 15), s3d.arc(center=(-38, 13), r=2, start=90, end=180)]), LEAF_THICKNESS)
plate = s3d.at(plate, z=RIB_HEIGHT)
notch = s3d.box("notch", NOTCH_WIDTH, NOTCH_DEPTH, NOTCH_DEPTH)
notch = s3d.at(notch, y=-LEAF_WIDTH / 2 + NOTCH_DEPTH / 2, z=RIB_HEIGHT + LEAF_THICKNESS / 2)
s3d.cut(plate, notch)
rib = s3d.box("rib", LEAF_LENGTH - 2 * RIB_INSET, RIB_WIDTH, RIB_HEIGHT)
s3d.join(plate, rib)
# Hinge bore enters from the negative-Y edge.
s3d.hole(plate, HINGE_PIN_DIAMETER, depth=HINGE_PIN_DEPTH, on=s3d.Frame((0, -LEAF_WIDTH / 2, RIB_HEIGHT + LEAF_THICKNESS / 2), normal=(0, 1, 0)))
# Six blind bores enter from the positive-Y edge.
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COUNT, 1, (LEAF_LENGTH - 2 * HOLE_MARGIN) / (HOLE_COUNT - 1), on=s3d.Frame((0, LEAF_WIDTH / 2, RIB_HEIGHT + LEAF_THICKNESS / 2), normal=(0, -1, 0))))
slot = s3d.box("slot", SLOT_DEPTH, SLOT_WIDTH, SLOT_DEPTH)
slot = s3d.at(slot, x=LEAF_LENGTH / 2 - SLOT_DEPTH / 2, z=RIB_HEIGHT + LEAF_THICKNESS / 2)
s3d.cut(plate, slot)
# The bottom bore and its countersink are centred through the reinforcing rib.
s3d.hole(plate, HOLE_DIAMETER, depth=LEAF_THICKNESS, on=s3d.Frame((0, 0, 0)))
s3d.chamfer(plate, CHAMFER_DIST, angle=50)