import sand3d as s3d
THICKNESS = 1.0
MAIN_HOLE_DIAMETER = 65.75
SMALL_HOLE_DIAMETER = 10.0
# Measured outline arc points, rounded to 0.01 mm in the original plate sketch.
OUTER_ARCS = [((-43.59, 46.48), (-48.33, 42.54), (-49.86, 36.58)), ((-49.86, 36.58), (-41.03, -12.17), (-6.43, -47.63)), ((-6.43, -47.63), (0.54, -50.06), (7.28, -47.04)), ((7.28, -47.04), (42.80, -13.08), (54.02, 34.78)), ((54.02, 34.78), (52.25, 41.94), (46.05, 45.95)), ((46.05, 45.95), (1.30, 57.69), (-43.59, 46.48))]
profile = s3d.poly([OUTER_ARCS[0][0]] + [s3d.arc(through=a[1], to=a[2]) for a in OUTER_ARCS])
plate = s3d.extrude("Plate", profile, THICKNESS, on=s3d.Frame(origin=(-1.84, -3.81, 0)))
# Hole centres are measured sketch coordinates, rounded to 0.01 mm.
s3d.hole(plate, MAIN_HOLE_DIAMETER, on=(1.78, 9.77))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=[(44.11, 36.14), (0.11, -40.07), (-39.88, 37.19)])