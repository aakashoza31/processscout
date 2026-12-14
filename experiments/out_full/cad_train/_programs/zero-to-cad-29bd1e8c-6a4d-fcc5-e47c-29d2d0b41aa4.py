import sand3d as s3d

DIAMETER = 4
HEIGHT = 2

prism = s3d.extrude("hexagonal_prism", s3d.polygon(6, DIAMETER), HEIGHT)