import sand3d as s3d

DEPTH = 254

# Named pentagonal cross-section sketch points, rounded to 0.01 mm.
CROSS_SECTION = [(-22.44, 38.33), (29.52, 33.19), (40.69, -17.82), (-4.37, -44.20), (-43.39, -9.50)]

prism = s3d.extrude("Pentagonal prism", s3d.poly(CROSS_SECTION), DEPTH)
s3d.at(prism, x=1.35, y=2.94)