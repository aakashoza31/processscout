import sand3d as s3d

LENGTH = 220.0
WIDTH = 90.0
HEIGHT = 80.0
END_CHAMFER = 14.0
CHAMFER_HEIGHT = 30.0
HOLE_SPACING = 90.0
HOLE_RADIUS = 29.5
CORNER_FILLET = 5.0
HOLE_DEPTH = 25.5
HOLE_SIDES = 6

body = s3d.loft("body",
    s3d.at(s3d.rect(LENGTH, WIDTH), z=0),
    s3d.at(s3d.rect(LENGTH, WIDTH), z=CHAMFER_HEIGHT),
    s3d.at(s3d.rect(LENGTH - 2 * END_CHAMFER, WIDTH), z=HEIGHT))
hole_profile = s3d.polygon(HOLE_SIDES, HOLE_RADIUS * 2)
hole_profile = s3d.poly([(-HOLE_RADIUS, 0), (-HOLE_RADIUS / 2, -HOLE_RADIUS * 0.866), (HOLE_RADIUS / 2, -HOLE_RADIUS * 0.866), (HOLE_RADIUS, 0), (HOLE_RADIUS / 2, HOLE_RADIUS * 0.866), (-HOLE_RADIUS / 2, HOLE_RADIUS * 0.866)], fillet=CORNER_FILLET)
s3d.pocket(body, hole_profile, depth=HOLE_DEPTH, on=s3d.ring(2, HOLE_SPACING / 2).move(z=HEIGHT).turn(rz=30))