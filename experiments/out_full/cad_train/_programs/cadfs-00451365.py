import sand3d as s3d
OUTER_DIAMETER = 25.0
BORE_DIAMETER = 17.01
HEIGHT = 10.0
BORE_DEPTH = 27.2
CHAMFER_VERTICAL = 2.5
CHAMFER_RADIAL = 3.0
outer_radius = OUTER_DIAMETER / 2
bore_radius = BORE_DIAMETER / 2
outer_top_radius = outer_radius - CHAMFER_RADIAL
chamfer_start_z = HEIGHT - CHAMFER_VERTICAL
ring = s3d.revolve("ChamferedRing", [(bore_radius, 0), (outer_radius, 0), (outer_radius, chamfer_start_z), (outer_top_radius, HEIGHT), (bore_radius, HEIGHT)])