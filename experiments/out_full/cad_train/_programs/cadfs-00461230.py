import sand3d as s3d

HEIGHT = 25.4

# Outline vertices are the source sketch points translated by half the outline's x and y spans; coordinates are rounded to 0.01 mm.
PROFILE_POINTS = [(9.39, 44.96), (69.98, -9.24), (-12.37, -44.96), (-69.98, -15.50)]
part = s3d.extrude("Extruded_Profile", s3d.poly(PROFILE_POINTS), HEIGHT)
