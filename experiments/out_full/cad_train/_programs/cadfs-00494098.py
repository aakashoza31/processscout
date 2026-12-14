import sand3d as s3d

RADIUS = 75.02
DEPTH = 200

prism = s3d.extrude("PentagonalPrism", s3d.polygon(5, 2 * RADIUS), DEPTH)
prism = s3d.at(prism, y=-7.16, rz=90)
