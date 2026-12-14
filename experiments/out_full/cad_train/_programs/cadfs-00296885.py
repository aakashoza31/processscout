import sand3d as s3d

EXTRUSION_DEPTH = 17.78

# Hexagonal sketch outline in the source's sketch-plane coordinates.
HEXAGON_PROFILE = [(28.67, 50.40), (57.99, 0.37), (29.31, -50.03), (-28.67, -50.40), (-57.99, -0.37), (-29.31, 50.03)]

prism = s3d.extrude("HexagonalPrism", s3d.poly(HEXAGON_PROFILE), EXTRUSION_DEPTH)