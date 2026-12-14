import sand3d as s3d

FLANGE_OUTER_DIA = 80.0
FLANGE_THICKNESS = 10.0
HUB_DIA = 30.0
HOLE_DIA = 12.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 2.0
FILLET_RADIUS = 2.0
RIB_WIDTH = 4.0
RIB_HEIGHT = FLANGE_THICKNESS

flange = s3d.extrude("parametric flange", s3d.circle(FLANGE_OUTER_DIA), FLANGE_THICKNESS)
s3d.fillet(flange, FILLET_RADIUS, edges="all")
hub = s3d.extrude("hub", s3d.circle(HUB_DIA), FLANGE_THICKNESS)
s3d.join(flange, hub)
rib = s3d.extrude("radial rib", s3d.rect(RIB_WIDTH, FLANGE_OUTER_DIA / 2 - HUB_DIA / 2), RIB_HEIGHT)
ribs = s3d.at(s3d.copy(rib), on=s3d.ring(4, 32.5))
s3d.delete(rib)
s3d.join(flange, ribs)
groove_center = (HUB_DIA / 2 + FLANGE_OUTER_DIA / 2) / 2
groove = s3d.tube("underside groove", 2 * (groove_center + GROOVE_WIDTH / 2), 2 * (groove_center - GROOVE_WIDTH / 2), GROOVE_DEPTH + GROOVE_DEPTH / 10)
groove = s3d.at(groove, z=-GROOVE_DEPTH)
s3d.cut(flange, groove)
s3d.hole(flange, HOLE_DIA)