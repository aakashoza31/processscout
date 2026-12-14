import sand3d as s3d

EXTRUSION_DEPTH = 10

# Ordered measured vertices of the six-sided outer and inner profiles, in millimetres.
outer_profile = [(18.84, -5.04), (5.06, -18.83), (-13.78, -13.80), (-18.84, 5.04), (-5.06, 18.83), (13.78, 13.80)]
inner_profile = [(16.91, -4.52), (4.54, -16.90), (-12.37, -12.38), (-16.91, 4.52), (-4.54, 16.90), (12.37, 12.38)]

outer = s3d.extrude("HexagonalRing", s3d.poly(outer_profile), EXTRUSION_DEPTH)
inner = s3d.extrude("opening", s3d.poly(inner_profile), EXTRUSION_DEPTH)
s3d.cut(outer, inner)