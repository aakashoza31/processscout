import sand3d as s3d

COVER_DIAMETER = 80.0
COVER_THICKNESS = 5.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 2.0
RIB_COUNT = 12
OVERLAP = 0.3
FILLET_RADIUS = 1.0
CENTRAL_HOLE_DIAMETER = 5.0
CBORE_DIAMETER = 8.0
CBORE_DEPTH = 2.0

cover = s3d.extrude("Cover", s3d.circle(COVER_DIAMETER), COVER_THICKNESS)
rib_radius = COVER_DIAMETER / 2 + RIB_THICKNESS / 2 - OVERLAP
rib = s3d.extrude("rib", s3d.rect(RIB_THICKNESS, COVER_THICKNESS), COVER_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_radius), z=0)
s3d.join(cover, ribs)
s3d.fillet(cover, FILLET_RADIUS, edges="top")
s3d.hole(cover, CENTRAL_HOLE_DIAMETER, cbore=(CBORE_DIAMETER, CBORE_DEPTH))