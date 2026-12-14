import sand3d as s3d

OUTER_HEX_RADIUS = 30.0
WALL_THICKNESS = 1.0
CHANNEL_LENGTH = 80.0
FILLET_RADIUS = 0.5
HOLE_DIAMETER = 4.5
HOLE_SPACING = 20.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 5.0
RIB_OFFSET = 15.0

outer_radius = OUTER_HEX_RADIUS / 2
inner_radius = outer_radius - WALL_THICKNESS
inner_length = CHANNEL_LENGTH - 2 * WALL_THICKNESS
profile_frame = s3d.Frame(origin=(-3.5, 0, 0)).turn(rz=30)
body = s3d.extrude("channel", s3d.polygon(6, OUTER_HEX_RADIUS), CHANNEL_LENGTH, on=profile_frame)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, CHANNEL_LENGTH), x=RIB_OFFSET - 3.5)
s3d.join(body, rib)
s3d.fillet(body, FILLET_RADIUS, edges="all")
cavity = s3d.extrude("cavity", s3d.polygon(6, inner_radius * 2), inner_length, on=profile_frame)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)