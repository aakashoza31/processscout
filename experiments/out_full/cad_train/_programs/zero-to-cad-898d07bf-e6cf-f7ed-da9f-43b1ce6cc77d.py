import sand3d as s3d

CUP_BODY_OUTER_RADIUS = 30.0
WALL_THICKNESS = 2.0
CUP_HEIGHT = 60.0
LIP_HEIGHT = 5.0
LIP_THICKNESS = 3.0
CHAMFER_DISTANCE = 1.0

r_inner = CUP_BODY_OUTER_RADIUS - WALL_THICKNESS
r_lip_outer = CUP_BODY_OUTER_RADIUS + LIP_THICKNESS
lip_bottom = CUP_HEIGHT - LIP_HEIGHT
outer_chamfer_level = CUP_HEIGHT - CHAMFER_DISTANCE
inner_chamfer_radius = r_inner + CHAMFER_DISTANCE
outer_chamfer_radius = r_lip_outer - CHAMFER_DISTANCE

s3d.revolve("mesh", [(r_inner, lip_bottom), (r_lip_outer, lip_bottom), (r_lip_outer, outer_chamfer_level), (outer_chamfer_radius, CUP_HEIGHT), (inner_chamfer_radius, CUP_HEIGHT), (r_inner, outer_chamfer_level)])