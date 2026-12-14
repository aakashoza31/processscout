import sand3d as s3d

INNER_RADIUS = 12.7
X_STEP_END = -38.1
X_BACK = -71.42

# Radial sketch vertices (axial x, radius), measured from the source profile and rounded to 0.01 mm.
SKETCH_PROFILE = [(0.0, INNER_RADIUS), (-38.1, INNER_RADIUS), (-38.1, 18.85), (-31.00, 20.07), (-27.58, 17.62), (-24.85, 28.27), (-18.71, 24.58), (-15.43, 35.92), (-12.70, 29.91), (-11.47, 44.11), (-9.83, 40.01), (0.0, 44.11)]
PROFILE = [(radius, axial + 38.1) for axial, radius in SKETCH_PROFILE]

part = s3d.revolve("RevolvedPart", PROFILE)
part = s3d.transform(part, x=-19.05, y=0, z=44.11, ry=90)