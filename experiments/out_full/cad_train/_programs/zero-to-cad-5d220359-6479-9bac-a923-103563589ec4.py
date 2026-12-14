import sand3d as s3d

SIDE_COUNT = 5
DIAMETER = 30
HEIGHT = 1.7

prism = s3d.extrude("Pentagon", s3d.polygon(SIDE_COUNT, DIAMETER), HEIGHT)
