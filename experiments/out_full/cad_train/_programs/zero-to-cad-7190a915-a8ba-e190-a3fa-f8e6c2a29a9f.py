import sand3d as s3d

BUSH_LENGTH = 70.0
OUTER_DIAMETER = 30.0
INNER_DIAMETER = 20.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = 2.0
RIB_SPACING = 15.0
RIB_COUNT = 3
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 4.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
rib_outer_radius = outer_radius + RIB_THICKNESS
profile = [(outer_radius - CHAMFER_DISTANCE, 0), (outer_radius, CHAMFER_DISTANCE), (outer_radius, RIB_SPACING / 2), (rib_outer_radius, RIB_SPACING / 2), (rib_outer_radius, RIB_SPACING / 2 + RIB_HEIGHT), (outer_radius, RIB_SPACING / 2 + RIB_HEIGHT), (outer_radius, RIB_SPACING / 2 + RIB_SPACING), (rib_outer_radius, RIB_SPACING / 2 + RIB_SPACING), (rib_outer_radius, RIB_SPACING / 2 + RIB_SPACING + RIB_HEIGHT), (outer_radius, RIB_SPACING / 2 + RIB_SPACING + RIB_HEIGHT), (outer_radius, RIB_SPACING / 2 + 2 * RIB_SPACING), (rib_outer_radius, RIB_SPACING / 2 + 2 * RIB_SPACING), (rib_outer_radius, RIB_SPACING / 2 + 2 * RIB_SPACING + RIB_HEIGHT), (outer_radius, RIB_SPACING / 2 + 2 * RIB_SPACING + RIB_HEIGHT), (outer_radius, BUSH_LENGTH - CHAMFER_DISTANCE), (outer_radius - CHAMFER_DISTANCE, BUSH_LENGTH), (inner_radius + CHAMFER_DISTANCE, BUSH_LENGTH), (inner_radius, BUSH_LENGTH - CHAMFER_DISTANCE), (inner_radius, CHAMFER_DISTANCE), (inner_radius + CHAMFER_DISTANCE, 0)]
bush = s3d.revolve("Bush", profile)
s3d.hole(bush, MOUNT_HOLE_DIAMETER, depth=OUTER_DIAMETER + 2 * RIB_THICKNESS, on=[s3d.Frame((outer_radius + RIB_THICKNESS / 2, 0, BUSH_LENGTH / 3), normal=(1, 0, 0)), s3d.Frame((outer_radius + RIB_THICKNESS / 2, 0, 2 * BUSH_LENGTH / 3), normal=(1, 0, 0))])