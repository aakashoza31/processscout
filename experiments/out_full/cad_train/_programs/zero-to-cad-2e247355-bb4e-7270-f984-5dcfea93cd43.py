import sand3d as s3d

CAP_OUTER_DIAMETER = 80.0
CAP_THICKNESS = 15.0
BORE_DIAMETER = 30.0
LIP_HEIGHT = 4.0
LIP_THICKNESS = 2.0
CHAMFER_DEPTH = 1.0
SPLIT_GAP_WIDTH = 0.8

cap_outer_radius = CAP_OUTER_DIAMETER / 2
bore_radius = BORE_DIAMETER / 2
lip_outer_radius = cap_outer_radius - LIP_THICKNESS
lip_inner_radius = bore_radius + LIP_THICKNESS
cap = s3d.revolve("cap", [
    (cap_outer_radius, 0),
    (cap_outer_radius, CAP_THICKNESS - LIP_HEIGHT),
    (lip_outer_radius, CAP_THICKNESS - LIP_HEIGHT),
    (lip_outer_radius, CAP_THICKNESS),
    (lip_inner_radius, CAP_THICKNESS),
    (lip_inner_radius, CAP_THICKNESS - LIP_HEIGHT),
    (bore_radius, CAP_THICKNESS - LIP_HEIGHT),
    (bore_radius, 0),
])
groove_outer_radius = bore_radius + LIP_THICKNESS / 2
groove_inner_radius = bore_radius - LIP_THICKNESS / 2
groove = s3d.tube("annular groove", groove_outer_radius * 2, groove_inner_radius * 2, LIP_THICKNESS)
s3d.cut(cap, groove)
top_cut = s3d.box("top cut", CAP_OUTER_DIAMETER, CHAMFER_DEPTH * 2, CHAMFER_DEPTH)
s3d.at(top_cut, z=CAP_THICKNESS - CHAMFER_DEPTH)
s3d.cut(cap, top_cut)
split_gap = s3d.box("split gap", SPLIT_GAP_WIDTH, CAP_OUTER_DIAMETER * 2, CAP_THICKNESS)
s3d.at(split_gap, x=cap_outer_radius - SPLIT_GAP_WIDTH / 2)
s3d.cut(cap, split_gap)