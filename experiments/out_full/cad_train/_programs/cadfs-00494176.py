import sand3d as s3d

EXTRUSION_DEPTH = 200.0

# Profile outline vertices, shifted to centre its bounding box in the XY plane, in mm.
CENTRED_PROFILE_POINTS = [(-38.62, 33.08), (-15.05, 48.93), (13.34, 49.08), (37.55, 34.66), (49.88, 9.08), (46.42, -19.11), (28.27, -40.95), (1.19, -49.52), (-26.21, -42.08), (-45.25, -21.01), (-49.88, 7.01)]

shape = s3d.extrude("ExtrudedProfile", s3d.poly(CENTRED_PROFILE_POINTS), EXTRUSION_DEPTH, both=True)
s3d.at(shape, z=EXTRUSION_DEPTH / 2)