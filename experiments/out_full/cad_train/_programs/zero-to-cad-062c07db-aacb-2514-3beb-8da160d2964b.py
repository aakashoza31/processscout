import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 8.0
RECESS_RADIUS = 20.0
RECESS_DEPTH = 6.0
WALL_FILLET_RADIUS = 1.0
OUTER_CHAMFER = 0.5
HOLE_DIAMETER = 8.0
HOLE_PATTERN_RADIUS = 30.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 4.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=OUTER_CHAMFER), PLATE_THICKNESS)
recess_bottom = PLATE_THICKNESS - RECESS_DEPTH
recess_profile = s3d.poly([(0, recess_bottom), (RECESS_RADIUS - WALL_FILLET_RADIUS, recess_bottom), s3d.arc(center=(RECESS_RADIUS - WALL_FILLET_RADIUS, recess_bottom + WALL_FILLET_RADIUS), r=WALL_FILLET_RADIUS, start=-90, end=0), (RECESS_RADIUS, PLATE_THICKNESS + WALL_FILLET_RADIUS), (0, PLATE_THICKNESS + WALL_FILLET_RADIUS)])
recess_tool = s3d.revolve("Recess tool", recess_profile)
plate = s3d.cut(plate, recess_tool)
rib_x = s3d.box("Longitudinal rib", RIB_THICKNESS, PLATE_LENGTH, RIB_HEIGHT)
rib_x = s3d.at(rib_x, z=recess_bottom)
rib_y = s3d.box("Transverse rib", PLATE_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
rib_y = s3d.at(rib_y, z=recess_bottom)
plate = s3d.join(plate, rib_x, rib_y)
