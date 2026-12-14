import sand3d as s3d

EXTRUDE_OFFSET = 25.4
EXTRUDE_DEPTH = 7.366

# Original traced sketch-profile vertices in millimetres, rounded to 0.01.
HEXAGON_PROFILE_POINTS = [(14.34, 0.50), (37.70, -14.13), (40.82, -41.50), (21.36, -61.01), (-6.02, -57.96), (-20.72, -34.65), (-11.65, -8.63)]
TRIANGLE_PROFILE_POINTS = [(49.76, -67.64), (-10.17, -7.15), (72.18, 14.50)]

hexagon = s3d.extrude("HexagonProfile", s3d.poly(HEXAGON_PROFILE_POINTS), EXTRUDE_DEPTH)
triangle = s3d.extrude("TriangleProfile", s3d.poly(TRIANGLE_PROFILE_POINTS), EXTRUDE_DEPTH)
hexagon = s3d.at(hexagon, x=-25.73, y=26.57)
triangle = s3d.at(triangle, x=-25.73, y=26.57)
s3d.join(hexagon, triangle)