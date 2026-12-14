import sand3d as s3d

LENGTH = 1219.2
WIDTH = 177.8
DEPTH = 25.4
FILLET_RADIUS = 12.7

solid = s3d.extrude("FilletedSolid", s3d.poly([
    (-WIDTH / 2, 0),
    (WIDTH / 2, 0),
    (WIDTH / 2, DEPTH),
    (-WIDTH / 2 + FILLET_RADIUS, DEPTH),
    s3d.tangent_arc((-WIDTH / 2, DEPTH - FILLET_RADIUS)),
]), LENGTH, both=True)
solid = s3d.transform(solid, rx=90, rz=90)