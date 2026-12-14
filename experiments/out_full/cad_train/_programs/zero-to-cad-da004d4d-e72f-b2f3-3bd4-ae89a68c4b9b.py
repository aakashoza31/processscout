import sand3d as s3d

BODY_LENGTH = 80
OUTER_RADIUS = 25
INNER_RADIUS = 12
BORE_BOTTOM_RADIUS = INNER_RADIUS - 2
BORE_TOP_RADIUS = INNER_RADIUS + 4
FILLET_RADIUS = 1.5
HOLE_DIAMETER = 5
HOLE_COUNT = 3
SLOT_WIDTH = 6
SLOT_LENGTH = 20
SLOT_DEPTH = 4
RIB_THICKNESS = 2
RIB_HEIGHT = 10
RIB_SPACING = 20

body = s3d.cylinder("body", OUTER_RADIUS * 2, BODY_LENGTH)
bore = s3d.at(s3d.cone("tapered_bore", BORE_BOTTOM_RADIUS * 2, BODY_LENGTH + 2 * FILLET_RADIUS, d2=BORE_TOP_RADIUS * 2), z=-FILLET_RADIUS)
s3d.cut(body, bore)
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, (OUTER_RADIUS + INNER_RADIUS) / 2))
rib = s3d.at(s3d.box("external_rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), x=OUTER_RADIUS)
rib_path = s3d.spline([(0, 0, RIB_SPACING / 2), (0, 0, BODY_LENGTH - RIB_SPACING / 2)])
ribs = s3d.at(rib, on=s3d.along(rib_path, count=int(BODY_LENGTH / RIB_SPACING)))
s3d.join(body, ribs)
s3d.soften(body, FILLET_RADIUS)
