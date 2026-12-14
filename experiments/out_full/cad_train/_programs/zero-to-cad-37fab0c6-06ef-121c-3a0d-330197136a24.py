import sand3d as s3d

OUTER_DIAMETER = 30.0
INNER_DIAMETER = 20.0
BUSHING_LENGTH = 40.0
CLIP_THICKNESS = 4.0
CLIP_HEIGHT = 6.0
CLIP_SLOT_WIDTH = 6.0
CHAMFER_SIZE = 1.0

outer_radius = OUTER_DIAMETER / 2
flange_outer_radius = outer_radius + CLIP_THICKNESS
flange_chamfer_radius = flange_outer_radius - CHAMFER_SIZE
top_chamfer_radius = outer_radius - CHAMFER_SIZE

s3d.revolve("bushing", [
    (0.0, 0.0),
    (flange_chamfer_radius, 0.0),
    (flange_outer_radius, CHAMFER_SIZE),
    (flange_outer_radius, CLIP_HEIGHT - CHAMFER_SIZE),
    (flange_chamfer_radius, CLIP_HEIGHT),
    (outer_radius, CLIP_HEIGHT),
    (outer_radius, BUSHING_LENGTH - CHAMFER_SIZE),
    (top_chamfer_radius, BUSHING_LENGTH),
    (0.0, BUSHING_LENGTH),
])