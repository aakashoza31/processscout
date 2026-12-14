import sand3d as s3d

FLANGE_RADIUS = 45.0
FLANGE_THICKNESS = 8.0
INNER_RADIUS = 15.0
RIB_COUNT = 6
RIB_THICKNESS = 4.0
RIB_HEIGHT = 3.0
HOLE_DIAMETER = 5.0
HOLE_DEPTH = 6.0
HOLE_RADIUS_FROM_CENTER = 30.0
CORNER_FILLET_RADIUS = 4.0
CHAMFER_DISTANCE = 0.8

rib_length = FLANGE_RADIUS - INNER_RADIUS
rib_center_radius = INNER_RADIUS + rib_length / 2
part = s3d.cylinder("Flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS)
s3d.fillet(part, CORNER_FILLET_RADIUS, edges="top")
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, rib_length, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, rib_center_radius))
ribs = s3d.at(ribs, z=-RIB_HEIGHT)
s3d.join(part, ribs)
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(12, HOLE_RADIUS_FROM_CENTER))
s3d.chamfer(part, CHAMFER_DISTANCE, angle=30)