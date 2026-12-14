import sand3d as s3d

OVERALL_RADIUS = 22.5
NOTCH_RADIUS = 10.0
EXTRUSION_DEPTH = 1820.0
PROFILE_EXPONENT = 1.1

profile = s3d.superellipse(OVERALL_RADIUS * 2, OVERALL_RADIUS * 2, n=PROFILE_EXPONENT)
part = s3d.extrude("ParametricExtrusion", profile, EXTRUSION_DEPTH)
s3d.soften(part, 0.35, angle=30)