import sand3d as s3d
CAP_OUTER_DIAMETER = 60
CAP_HEIGHT = 30
WALL_THICKNESS = 4
FLANGE_HEIGHT = 4
FLANGE_RADIAL_EXTENSION = 6
VENT_HOLE_DIAMETER = 4
VENT_HOLE_COUNT = 6
CHAMFER_DISTANCE = 1
SEAL_LIP_HEIGHT = 2
SEAL_LIP_THICKNESS = 1
RIB_WIDTH = 6
RIB_THICKNESS = 2
RIB_HEIGHT = 12
outer_radius = CAP_OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
body_height = CAP_HEIGHT - FLANGE_HEIGHT
flange_outer_radius = outer_radius + FLANGE_RADIAL_EXTENSION
seal_lip_radius = inner_radius - SEAL_LIP_THICKNESS
vent_radius_position = outer_radius - WALL_THICKNESS / 2
body = s3d.cylinder("body", CAP_OUTER_DIAMETER, body_height)
s3d.cut(body, s3d.cylinder("cavity", inner_radius * 2, body_height))
s3d.join(body, s3d.at(s3d.cylinder("flange", flange_outer_radius * 2, FLANGE_HEIGHT - CHAMFER_DISTANCE), z=body_height))
s3d.join(body, s3d.at(s3d.extrude("flange chamfer", s3d.circle(flange_outer_radius * 2), CHAMFER_DISTANCE, taper=45), z=body_height + FLANGE_HEIGHT - CHAMFER_DISTANCE))
s3d.join(body, s3d.at(s3d.cylinder("seal lip", seal_lip_radius * 2, SEAL_LIP_HEIGHT), z=body_height - SEAL_LIP_HEIGHT))
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), z=body_height / 2)
s3d.join(body, rib)
vents = s3d.at(s3d.cylinder("vent tool", VENT_HOLE_DIAMETER, WALL_THICKNESS * 4), on=s3d.ring(VENT_HOLE_COUNT, vent_radius_position).turn(ry=90))
s3d.cut(body, vents)