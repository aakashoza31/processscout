import sand3d as s3d

PULLEY_DIAMETER = 80.0
CORE_DIAMETER = 30.0
WIDTH = 20.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 4.0
RIB_COUNT = 8
GROOVE_WIDTH = 10.0
GROOVE_DEPTH = 2.0
HOLE_DIAMETER = 5.0
HOLE_PITCH_ANGLE = 45.0

outer_radius = PULLEY_DIAMETER / 2
inner_radius = CORE_DIAMETER / 2
half_width = WIDTH / 2
half_groove = GROOVE_WIDTH / 2
pulley = s3d.revolve("Pulley", [(inner_radius, -half_width), (outer_radius, -half_width), (outer_radius, -half_groove), (outer_radius - GROOVE_DEPTH, 0), (outer_radius, half_groove), (outer_radius, half_width), (inner_radius, half_width)])
ribs = s3d.at(s3d.box("Rib", RIB_HEIGHT, RIB_WIDTH, WIDTH), on=s3d.ring(RIB_COUNT, outer_radius - RIB_HEIGHT / 2), z=-half_width)
s3d.join(pulley, ribs)
s3d.hole(pulley, HOLE_DIAMETER, depth=WIDTH * 1.2, on=s3d.ring(4, inner_radius, start=HOLE_PITCH_ANGLE).move(z=WIDTH * 0.6))