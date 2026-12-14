import sand3d as s3d
OUTER_RADIUS = 10.0
BASE_BORE_RADIUS = 5.25
UPPER_BORE_RADIUS = 2.25
OVERALL_DEPTH = 10.0
REINFORCEMENT_DEPTH = 3.0
OUTER_CHAMFER_RADIAL = 2.0
OUTER_CHAMFER_DEPTH = 8.0
INNER_CHAMFER_SIZE = 2.0
outer_bottom_radius = OUTER_RADIUS - OUTER_CHAMFER_RADIAL
inner_chamfer_top_z = INNER_CHAMFER_SIZE
base_bore_start_z = REINFORCEMENT_DEPTH
outer_chamfer_start_z = OVERALL_DEPTH - OUTER_CHAMFER_DEPTH
inner_chamfer_bottom_radius = UPPER_BORE_RADIUS + INNER_CHAMFER_SIZE
s3d.revolve("ParametricChamferedRing", [(outer_bottom_radius, 0.0), (OUTER_RADIUS, outer_chamfer_start_z), (OUTER_RADIUS, OVERALL_DEPTH), (BASE_BORE_RADIUS, OVERALL_DEPTH), (BASE_BORE_RADIUS, base_bore_start_z), (UPPER_BORE_RADIUS, base_bore_start_z), (UPPER_BORE_RADIUS, inner_chamfer_top_z), (inner_chamfer_bottom_radius, 0.0)])