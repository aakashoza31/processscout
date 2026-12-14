import sand3d as s3d
BASE_WIDTH = 70
BASE_HEIGHT = 70
OUTER_RADIUS = 40
BASE_THICKNESS = 8
CONDUIT_DIAMETER = 30
RIB_WIDTH = 5
RIB_HEIGHT = 4
BOLT_HOLE_DIAMETER = 6
BOLT_COUNT = 6
BOLT_CIRCLE_RADIUS = 35
RIM_FILLET = 2
rib_outer_radius = CONDUIT_DIAMETER / 2 + RIB_WIDTH
plate = s3d.box("Conduit flange", BASE_WIDTH, BASE_HEIGHT, BASE_THICKNESS)
round_extension = s3d.cylinder("Flange round extension", 2 * OUTER_RADIUS, BASE_THICKNESS)
s3d.join(plate, round_extension)
rib = s3d.at(s3d.tube("Raised rib", 2 * rib_outer_radius, CONDUIT_DIAMETER, RIB_HEIGHT), z=BASE_THICKNESS)
s3d.join(plate, rib)
s3d.hole(plate, CONDUIT_DIAMETER)
s3d.hole(plate, BOLT_HOLE_DIAMETER, on=s3d.ring(BOLT_COUNT, BOLT_CIRCLE_RADIUS))
s3d.fillet(plate, RIM_FILLET, edges="side")