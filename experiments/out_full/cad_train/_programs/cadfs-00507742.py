import sand3d as s3d

EXTRUSION_DEPTH = 254
# These are the six measured vertices of the original millimetre sketch, rounded to 0.01 mm.
HEX_VERTICES = [(43.72, 31.04), (48.74, -22.34), (5.02, -53.38), (-43.72, -31.04), (-48.74, 22.34), (-5.02, 53.38)]

prism = s3d.extrude("Hexagonal_prism", s3d.poly(HEX_VERTICES), EXTRUSION_DEPTH)