import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 4.0
BODY_HEIGHT = 30.0
FLANGE_HEIGHT = 5.0
FLANGE_RECESS_DEPTH = 6.0
RIB_COUNT = 8
RIB_THICKNESS = 2.0
RIB_HEIGHT = 12.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_COUNT = 4

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
flange_outer_radius = outer_radius + FLANGE_RECESS_DEPTH
total_height = BODY_HEIGHT + FLANGE_HEIGHT

retainer = s3d.cylinder("Retainer", 2 * flange_outer_radius, FLANGE_HEIGHT)
body = s3d.at(s3d.cylinder("Body", OUTER_DIAMETER, BODY_HEIGHT), z=FLANGE_HEIGHT)
s3d.join(retainer, body)
rib_tool = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, BODY_HEIGHT), z=FLANGE_HEIGHT)
ribs = s3d.at(rib_tool, x=inner_radius + RIB_THICKNESS / 2, on=s3d.ring(RIB_COUNT, 0))
s3d.join(retainer, ribs)
s3d.hole(retainer, 2 * inner_radius, depth=total_height)
s3d.hole(retainer, MOUNT_HOLE_DIAMETER, depth=FLANGE_HEIGHT, on=s3d.ring(MOUNT_HOLE_COUNT, flange_outer_radius - FLANGE_RECESS_DEPTH / 2))