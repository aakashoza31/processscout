import sand3d as s3d

BODY_LENGTH = 80.0
OUTER_DIAMETER = 50.0
WALL_THICKNESS = 5.0
BASE_FILLET_RADIUS = 2.0
FLANGE_EXTRA_DIA = 20.0
FLANGE_THICKNESS = 5.0
PORT_DIAMETER = 15.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 2.0
RIB_FILLET_RADIUS = 0.3
BOLT_HOLE_DIAMETER = 5.0
BOLT_HOLE_COUNT = 4
BOLT_HOLE_RADIUS = 30.0

outer_radius = OUTER_DIAMETER / 2.0
inner_radius = outer_radius - WALL_THICKNESS
flange_radius = outer_radius + FLANGE_EXTRA_DIA / 2.0
port_cutter_length = flange_radius * 2.0 + RIB_WIDTH + WALL_THICKNESS * 2.0

body = s3d.tube("Body", OUTER_DIAMETER, OUTER_DIAMETER - WALL_THICKNESS * 2.0, BODY_LENGTH)
flange = s3d.at(s3d.cylinder("Flange", flange_radius * 2.0, FLANGE_THICKNESS), z=BODY_LENGTH)
s3d.join(body, flange)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, BODY_LENGTH), x=inner_radius - RIB_HEIGHT / 2.0)
s3d.fillet(rib, RIB_FILLET_RADIUS, edges="side")
s3d.join(body, rib)
s3d.hole(body, PORT_DIAMETER, on=s3d.Frame((flange_radius + RIB_WIDTH, 0, BODY_LENGTH / 2.0), normal=(1, 0, 0)))
s3d.hole(body, PORT_DIAMETER, on=s3d.Frame((-outer_radius, 0, BODY_LENGTH / 2.0), normal=(1, 0, 0)))
s3d.hole(body, BOLT_HOLE_DIAMETER, on=s3d.ring(BOLT_HOLE_COUNT, BOLT_HOLE_RADIUS).move(z=BODY_LENGTH + FLANGE_THICKNESS))
s3d.fillet(body, BASE_FILLET_RADIUS, edges="bottom")