import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
PLATE_THICKNESS = 8.0
RIM_FILLET_RADIUS = 3.0
BLIND_HOLE_DIAMETER = 12.0
BLIND_HOLE_DEPTH = 6.0
KNURL_PITCH = 5.0
KNURL_WIDTH = 1.0
KNURL_DEPTH = 0.5
RIB_WIDTH = 6.0
RIB_THICKNESS = 2.0
RIB_OFFSET = 30.0
base = s3d.at(s3d.extrude("Washer", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS), z=2)
s3d.hole(base, INNER_DIAMETER)
s3d.fillet(base, RIM_FILLET_RADIUS)
s3d.pocket(base, s3d.rect(KNURL_WIDTH, KNURL_WIDTH), depth=KNURL_DEPTH, on=s3d.grid(16, 16, KNURL_PITCH, KNURL_PITCH).move(z=10))
rib_a = s3d.at(s3d.box("rib a", RIB_WIDTH, RIB_THICKNESS, RIB_THICKNESS), x=RIB_OFFSET, z=0)
rib_b = s3d.at(s3d.box("rib b", RIB_WIDTH, RIB_THICKNESS, RIB_THICKNESS), x=-RIB_OFFSET, z=0)
rib_c = s3d.at(s3d.box("rib c", RIB_WIDTH, RIB_THICKNESS, RIB_THICKNESS), y=RIB_OFFSET, z=0, rz=90)
rib_d = s3d.at(s3d.box("rib d", RIB_WIDTH, RIB_THICKNESS, RIB_THICKNESS), y=-RIB_OFFSET, z=0, rz=90)
s3d.join(base, rib_a, rib_b, rib_c, rib_d)