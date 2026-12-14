import sand3d as s3d

CLIP_TOTAL_LENGTH = 80.0
CLIP_OUTER_DIAMETER = 20.0
CLIP_WALL_THICKNESS = 2.0
CLIP_TIP_CHAMFER = 1.5
CLIP_TIP_LENGTH = 12.0
HEX_SLOT_FLAT_WIDTH = 8.0
HEX_SLOT_DEPTH = 4.0
HEX_SLOT_OFFSET_FROM_TIP = 20.0
CHAMFER_DISTANCE = 1.0

outer_radius = CLIP_OUTER_DIAMETER / 2
inner_radius = outer_radius - CLIP_WALL_THICKNESS
hex_polygon_diameter = HEX_SLOT_FLAT_WIDTH / 0.866
hex_center_z = CLIP_TOTAL_LENGTH - CLIP_TIP_LENGTH - HEX_SLOT_OFFSET_FROM_TIP
tip_radius = outer_radius - CLIP_TIP_CHAMFER
top_radius = tip_radius - CHAMFER_DISTANCE
tip_chamfer_start_z = CLIP_TOTAL_LENGTH - CHAMFER_DISTANCE
inner_cavity_depth = CLIP_TOTAL_LENGTH - CLIP_TIP_LENGTH

clip = s3d.revolve("clip", [(0, inner_cavity_depth), (0, CLIP_TOTAL_LENGTH), (top_radius, CLIP_TOTAL_LENGTH), (tip_radius, tip_chamfer_start_z), (outer_radius, inner_cavity_depth), (outer_radius, 0), (inner_radius, 0), (inner_radius, inner_cavity_depth)])