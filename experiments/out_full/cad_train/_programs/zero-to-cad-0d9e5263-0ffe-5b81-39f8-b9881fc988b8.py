import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 20.0
COLLAR_THICKNESS = 15.0
FLANGE_HEIGHT = 5.0
FLANGE_EXTENSION = 10.0
CENTRAL_BORE_DIAMETER = 12.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_RADIUS = (OUTER_DIAMETER / 2 + INNER_DIAMETER / 2) / 2
RELIEF_RADIUS = INNER_DIAMETER / 2 + 3.0
RELIEF_DEPTH = 3.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = COLLAR_THICKNESS / 2

base_height = COLLAR_THICKNESS - FLANGE_HEIGHT
flange_radius = OUTER_DIAMETER / 2 + FLANGE_EXTENSION
rib_center_radius = INNER_DIAMETER / 2 + RIB_THICKNESS / 2
result = s3d.cylinder("collar", OUTER_DIAMETER, base_height)
flange = s3d.at(s3d.cylinder("flange", flange_radius * 2, FLANGE_HEIGHT), z=base_height)
s3d.join(result, flange)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, COLLAR_THICKNESS, RIB_HEIGHT), on=s3d.ring(4, rib_center_radius), z=-RIB_HEIGHT / 2)
s3d.join(result, ribs)
s3d.hole(result, CENTRAL_BORE_DIAMETER)
s3d.hole(result, RELIEF_RADIUS, depth=RELIEF_DEPTH, on=(0, 0, COLLAR_THICKNESS))
s3d.hole(result, HOLE_DIAMETER, on=s3d.ring(4, HOLE_OFFSET_RADIUS))