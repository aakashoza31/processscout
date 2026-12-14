import sand3d as s3d

PULLEY_OUTER_DIAMETER = 80.0
PULLEY_HUB_DIAMETER = 30.0
PULLEY_THICKNESS = 12.0
SHAFT_BORE_DIAMETER = 10.0
RIB_PROTRUSION = 5.0
RIB_WIDTH = 6.0
RIB_COUNT = 12
VENT_HOLE_DIAMETER = 4.0
VENT_HOLE_COUNT = 8
CHAMFER_DISTANCE = 1.0
OVERLAP = 0.5

outer_radius = PULLEY_OUTER_DIAMETER / 2
mid_radius = (PULLEY_HUB_DIAMETER / 2 + outer_radius) / 2
base = s3d.cylinder("Pulley", PULLEY_OUTER_DIAMETER, PULLEY_THICKNESS)
rib_profile = s3d.rect(RIB_PROTRUSION, RIB_WIDTH, chamfer=CHAMFER_DISTANCE)
rib_x = outer_radius + RIB_PROTRUSION / 2 - OVERLAP - RIB_PROTRUSION / 2
rib = s3d.extrude("Rib", rib_profile, PULLEY_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, outer_radius + RIB_PROTRUSION / 2 - OVERLAP))
s3d.join(base, ribs)
s3d.hole(base, SHAFT_BORE_DIAMETER)
s3d.hole(base, VENT_HOLE_DIAMETER, on=s3d.ring(VENT_HOLE_COUNT, mid_radius))