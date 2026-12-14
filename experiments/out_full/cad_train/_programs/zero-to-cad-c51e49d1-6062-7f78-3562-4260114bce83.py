import sand3d as s3d
OUTER_DIAMETER = 60.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 3.0
VENT_WIDTH = 12.0
VENT_HEIGHT = 6.0
EDGE_FILLET_RADIUS = 0.8
CHAMFER_DISTANCE = 0.5
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 40.0
MOUNT_HOLE_OFFSET = 15.0
RIB_DIAMETER = 10.0
RIB_HEIGHT = 8.0
outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
cavity_height = CAP_HEIGHT - 2 * WALL_THICKNESS
vent_cutter_depth = WALL_THICKNESS + 0.2
body = s3d.cylinder('Cap', OUTER_DIAMETER, CAP_HEIGHT)
cavity = s3d.at(s3d.cylinder('Cavity', 2 * inner_radius, cavity_height), z=WALL_THICKNESS)
s3d.cut(body, cavity)
vent = s3d.at(s3d.box('Vent cutter', VENT_WIDTH, vent_cutter_depth, VENT_HEIGHT), x=outer_radius-WALL_THICKNESS/2, z=CAP_HEIGHT/2-VENT_HEIGHT/2)
s3d.cut(body, vent)
rib = s3d.at(s3d.cylinder('Internal rib', RIB_DIAMETER, RIB_HEIGHT), x=-outer_radius+WALL_THICKNESS/2, y=0, z=CAP_HEIGHT/2-RIB_DIAMETER/2, ry=90)
s3d.join(body, rib)