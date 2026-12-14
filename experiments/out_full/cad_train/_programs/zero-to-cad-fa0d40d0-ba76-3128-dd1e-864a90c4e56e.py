import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
HEIGHT = 20.0
RIB_RADIAL = 8.0
RIB_WIDTH = 6.0
RIB_COUNT = 6
FILLET_RADIUS = 2.0
OVERLAP = 0.2

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
rib_center = OUTER_DIAMETER / 2 + RIB_RADIAL / 2 - OVERLAP
ring = s3d.revolve("ring", s3d.poly([
    (outer_radius, 0),
    (outer_radius, HEIGHT - FILLET_RADIUS),
    s3d.arc(center=(outer_radius - FILLET_RADIUS, HEIGHT - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    (inner_radius + FILLET_RADIUS, HEIGHT),
    s3d.arc(center=(inner_radius + FILLET_RADIUS, HEIGHT - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180),
    (inner_radius, 0),
]))
rib = s3d.extrude("rib", s3d.rect(RIB_RADIAL, RIB_WIDTH, r=FILLET_RADIUS), HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_center))
s3d.join(ring, ribs)