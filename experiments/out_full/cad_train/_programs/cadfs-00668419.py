import sand3d as s3d

OUTER_DIAMETER = 10.0
STEM_DIAMETER = 5.0
BORE_DIAMETER = 2.5
STEM_LENGTH = 10.0
FLANGE_THICKNESS = 2.0
FLANGE_FILLET_RADIUS = 1.5
BORE_CHAMFER_WIDTH = 1.0
EXTRUSION_OFFSET = 25.0

flange_radius = OUTER_DIAMETER / 2
stem_radius = STEM_DIAMETER / 2
bore_radius = BORE_DIAMETER / 2
front_z = EXTRUSION_OFFSET + FLANGE_THICKNESS
flange_back_z = EXTRUSION_OFFSET
stem_back_z = flange_back_z - STEM_LENGTH
fillet_center_radius = flange_radius - FLANGE_FILLET_RADIUS
fillet_center_z = front_z - FLANGE_FILLET_RADIUS

s3d.revolve("ParametricFlangedSleeve", [
    (bore_radius, stem_back_z),
    (stem_radius, stem_back_z),
    (stem_radius, flange_back_z),
    (flange_radius, flange_back_z),
    (flange_radius, fillet_center_z),
    s3d.arc(center=(fillet_center_radius, fillet_center_z), r=FLANGE_FILLET_RADIUS, start=270, end=360),
    (bore_radius + BORE_CHAMFER_WIDTH, front_z),
    (bore_radius, front_z - BORE_CHAMFER_WIDTH),
    (bore_radius, flange_back_z),
])