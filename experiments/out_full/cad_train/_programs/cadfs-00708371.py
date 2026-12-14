import sand3d as s3d

OUTER_DIAMETER = 51.0
BORE_DIAMETER = 11.0
EXTRUSION_DEPTH = 70.0
EXTRUSION_OFFSET = 25.0
CHAMFER_WIDTH = 20.0

outer_radius = OUTER_DIAMETER / 2
bore_radius = BORE_DIAMETER / 2
shoulder_z = EXTRUSION_DEPTH - CHAMFER_WIDTH
top_radius = outer_radius - CHAMFER_WIDTH
ring = s3d.revolve("ChamferedRing", [(bore_radius, 0), (outer_radius, 0), (outer_radius, shoulder_z), (top_radius, EXTRUSION_DEPTH), (bore_radius, EXTRUSION_DEPTH)])