import sand3d as s3d
OUTER_DIAMETER = 80
INNER_DIAMETER = 48
THICKNESS = 5
BODY_THICKNESS = 8
RIB_WIDTH = 2
FLANGE_WIDTH = 15
SLOT_WIDTH = 6
SLOT_LENGTH = 30
SLOT_DEPTH = 2
BLIND_HOLE_DIAMETER = 8
BLIND_HOLE_DEPTH = 10
CHAMFER_SIZE = 2
inner_r = INNER_DIAMETER / 2
outer_r = inner_r + THICKNESS
rib_r = outer_r + RIB_WIDTH
flange_r = rib_r + FLANGE_WIDTH
blind_hole_center_radius = (INNER_DIAMETER / 2 + OUTER_DIAMETER / 2) / 2
body = s3d.revolve("Annular body", [(inner_r, 0), (flange_r, 0), (flange_r, BODY_THICKNESS - CHAMFER_SIZE), (flange_r - CHAMFER_SIZE, BODY_THICKNESS), (inner_r + CHAMFER_SIZE, BODY_THICKNESS), (inner_r, BODY_THICKNESS - CHAMFER_SIZE)])
s3d.hole(body, BLIND_HOLE_DIAMETER, on=(blind_hole_center_radius, 0), depth=BLIND_HOLE_DEPTH)