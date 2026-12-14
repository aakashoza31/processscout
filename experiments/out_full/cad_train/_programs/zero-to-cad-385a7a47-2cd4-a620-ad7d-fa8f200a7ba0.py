import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 30.0
CONE_TOP_RADIUS = 12.0
CONE_HEIGHT = 15.0
BODY_HEIGHT = 35.0
FLANGE_THICKNESS = 5.0
FLANGE_EXTENSION = 5.0
MATING_FILLET = 2.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_DIAMETER = 5.0
RIB_COUNT = 4
RIB_THICKNESS = 2.0
RIB_HEIGHT = 10.0

body_cylinder_height = BODY_HEIGHT - FLANGE_THICKNESS
flange_radius = OUTER_RADIUS + FLANGE_EXTENSION
mount_hole_circle_radius = OUTER_RADIUS + FLANGE_EXTENSION / 2
rib_extrusion_height = BODY_HEIGHT - FLANGE_THICKNESS

body = s3d.at(s3d.cylinder("body", OUTER_RADIUS * 2, body_cylinder_height), z=FLANGE_THICKNESS)
s3d.fillet(body, MATING_FILLET, edges="top")
flange = s3d.cylinder("flange", flange_radius * 2, FLANGE_THICKNESS)
s3d.join(body, flange)
cavity = s3d.cone("cavity", CONE_TOP_RADIUS * 2, BODY_HEIGHT + 1.0, d2=INNER_RADIUS * 2)
s3d.cut(body, cavity)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, mount_hole_circle_radius))
rib_tool = s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, rib_extrusion_height)
ribs = s3d.at(rib_tool, x=INNER_RADIUS - RIB_THICKNESS / 2, on=s3d.ring(RIB_COUNT, 0))
s3d.join(body, ribs)
