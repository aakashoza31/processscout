import sand3d as s3d

EXTRUSION_DEPTH = 5.0
EXTRUSION_OFFSET = 25.4

# Successive short runs of the centered source sketch outline (millimetres).
PROFILE_RUN_1 = [(37.10, 157.92), (12.96, -131.68), (6.64, -137.50), (-57.52, -137.50), s3d.arc(through=(-61.06, -138.96), to=(-62.52, -142.50)), (-62.52, -157.50)]
PROFILE_RUN_2 = [s3d.arc(through=(-61.06, -161.04), to=(-57.52, -162.50)), (6.64, -162.50), s3d.arc(through=(27.86, -154.22), to=(37.88, -133.75)), (47.15, -22.45), (37.57, -22.45), (37.57, -17.50)]
PROFILE_RUN_3 = [(47.57, -17.50), (62.52, 161.96), s3d.arc(through=(62.39, 162.34), to=(62.02, 162.50)), (42.08, 162.50), s3d.arc(through=(38.69, 161.18), to=(37.10, 157.92))]
profile = s3d.poly(PROFILE_RUN_1 + PROFILE_RUN_2 + PROFILE_RUN_3)
s3d.extrude("Extruded profile", profile, EXTRUSION_DEPTH)
