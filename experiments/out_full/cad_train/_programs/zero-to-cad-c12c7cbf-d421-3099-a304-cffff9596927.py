import sand3d as s3d

ARM_SPAN = 40.0
ARM_WIDTH = 20.0
THICKNESS = 10.0
CENTRAL_DIAMETER = ARM_WIDTH - 4.0
FILLET_RADIUS = 2.0
EDGE_MARGIN = 2.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = THICKNESS - 2.0
HOLE_COUNT = 6

base = s3d.extrude("cross", s3d.poly([(-ARM_WIDTH/2, -ARM_SPAN), (ARM_WIDTH/2, -ARM_SPAN), (ARM_WIDTH/2, -ARM_WIDTH/2), (ARM_SPAN, -ARM_WIDTH/2), (ARM_SPAN, ARM_WIDTH/2), (ARM_WIDTH/2, ARM_WIDTH/2), (ARM_WIDTH/2, ARM_SPAN), (-ARM_WIDTH/2, ARM_SPAN), (-ARM_WIDTH/2, ARM_WIDTH/2), (-ARM_SPAN, ARM_WIDTH/2), (-ARM_SPAN, -ARM_WIDTH/2), (-ARM_WIDTH/2, -ARM_WIDTH/2)], fillet=FILLET_RADIUS), THICKNESS)
s3d.hole(base, CENTRAL_DIAMETER)

side_x = s3d.Frame((ARM_SPAN, 0, THICKNESS/2), normal=(1, 0, 0), up=(0, 0, 1))
side_x_neg = s3d.Frame((-ARM_SPAN, 0, THICKNESS/2), normal=(-1, 0, 0), up=(0, 0, 1))
side_y = s3d.Frame((0, ARM_SPAN, THICKNESS/2), normal=(0, 1, 0), up=(0, 0, 1))
side_y_neg = s3d.Frame((0, -ARM_SPAN, THICKNESS/2), normal=(0, -1, 0), up=(0, 0, 1))
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[side_x.move(y=-ARM_WIDTH/2+EDGE_MARGIN), side_x.move(y=-ARM_WIDTH/2+EDGE_MARGIN+3.2), side_x.move(y=-ARM_WIDTH/2+EDGE_MARGIN+6.4), side_x.move(y=-ARM_WIDTH/2+EDGE_MARGIN+9.6), side_x.move(y=-ARM_WIDTH/2+EDGE_MARGIN+12.8), side_x.move(y=ARM_WIDTH/2-EDGE_MARGIN), side_x_neg.move(y=-ARM_WIDTH/2+EDGE_MARGIN), side_x_neg.move(y=-ARM_WIDTH/2+EDGE_MARGIN+3.2), side_x_neg.move(y=-ARM_WIDTH/2+EDGE_MARGIN+6.4), side_x_neg.move(y=-ARM_WIDTH/2+EDGE_MARGIN+9.6), side_x_neg.move(y=-ARM_WIDTH/2+EDGE_MARGIN+12.8), side_x_neg.move(y=ARM_WIDTH/2-EDGE_MARGIN), side_y.move(x=-ARM_WIDTH/2+EDGE_MARGIN), side_y.move(x=-ARM_WIDTH/2+EDGE_MARGIN+3.2), side_y.move(x=-ARM_WIDTH/2+EDGE_MARGIN+6.4), side_y.move(x=-ARM_WIDTH/2+EDGE_MARGIN+9.6), side_y.move(x=-ARM_WIDTH/2+EDGE_MARGIN+12.8), side_y.move(x=ARM_WIDTH/2-EDGE_MARGIN), side_y_neg.move(x=-ARM_WIDTH/2+EDGE_MARGIN), side_y_neg.move(x=-ARM_WIDTH/2+EDGE_MARGIN+3.2), side_y_neg.move(x=-ARM_WIDTH/2+EDGE_MARGIN+6.4), side_y_neg.move(x=-ARM_WIDTH/2+EDGE_MARGIN+9.6), side_y_neg.move(x=-ARM_WIDTH/2+EDGE_MARGIN+12.8), side_y_neg.move(x=ARM_WIDTH/2-EDGE_MARGIN)])
s3d.pocket(base, s3d.rect(ARM_WIDTH-4, ARM_WIDTH-4), depth=2.0, on=base.face("bottom"))
