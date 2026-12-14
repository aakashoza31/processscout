import sand3d as s3d

OUTER_RADIUS = 30.0
THICKNESS = 6.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 20.0
BLIND_HOLE_DIA = 6.0
BLIND_HOLE_DEPTH = 4.0
MOUNTING_HOLE_DIA = 3.0
MOUNTING_HOLE_COUNT = 4
MOUNTING_HOLE_RADIUS = 22.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 2.0
RIB_OFFSET = 12.0
EDGE_CHAMFER = 1.0

plate = s3d.extrude("plate", s3d.circle(OUTER_RADIUS * 2), THICKNESS)
slot = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS + RIB_HEIGHT + BLIND_HOLE_DEPTH), x=OUTER_RADIUS / 2, z=-BLIND_HOLE_DEPTH)
s3d.cut(plate, slot)
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_WIDTH), THICKNESS + RIB_HEIGHT)
ribs = s3d.at(rib, on=[s3d.Frame((RIB_OFFSET, 0, 0)), s3d.Frame((-RIB_OFFSET, 0, 0)), s3d.Frame((0, RIB_OFFSET, 0)), s3d.Frame((0, -RIB_OFFSET, 0))])
s3d.join(plate, ribs)
s3d.hole(plate, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=s3d.Frame((0, 0, THICKNESS + RIB_HEIGHT)))
s3d.hole(plate, MOUNTING_HOLE_DIA, on=s3d.ring(MOUNTING_HOLE_COUNT, MOUNTING_HOLE_RADIUS))
s3d.chamfer(plate, EDGE_CHAMFER, edges="side", angle=89.0)
