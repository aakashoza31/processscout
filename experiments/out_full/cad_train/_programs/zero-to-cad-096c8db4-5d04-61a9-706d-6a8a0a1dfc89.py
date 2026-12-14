import sand3d as s3d

OVERALL_DIAMETER = 80.0
COVER_HEIGHT = 8.0
WALL_THICKNESS = 4.0
APERTURE_DIAMETER = 30.0
CHAMFER_SIZE = 1.0
LIP_WIDTH = 4.0
LIP_HEIGHT = 2.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 2.0
RIB_COUNT = 6
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_MARGIN = 8.0
VENT_SLOT_WIDTH = 5.0
VENT_SLOT_LENGTH = 20.0
VENT_SLOT_COUNT = 2
VENT_SLOT_START_ANGLE = 45.0

outer_radius = OVERALL_DIAMETER / 2
inner_cavity_radius = outer_radius - WALL_THICKNESS
base = s3d.cylinder("base", OVERALL_DIAMETER, COVER_HEIGHT)
s3d.hole(base, 2 * inner_cavity_radius, depth=COVER_HEIGHT)
lip = s3d.at(s3d.cylinder("lip", OVERALL_DIAMETER + 2 * LIP_WIDTH, LIP_HEIGHT), z=COVER_HEIGHT)
s3d.join(base, lip)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), on=s3d.ring(RIB_COUNT, outer_radius - RIB_THICKNESS / 2))
s3d.join(base, ribs)
s3d.hole(base, MOUNT_HOLE_DIA, depth=COVER_HEIGHT + LIP_HEIGHT, on=s3d.ring(MOUNT_HOLE_COUNT, outer_radius - MOUNT_HOLE_MARGIN, on=base.face("top")))
vents = s3d.at(s3d.box("vent", VENT_SLOT_WIDTH, VENT_SLOT_LENGTH, LIP_HEIGHT), on=s3d.ring(VENT_SLOT_COUNT, outer_radius + LIP_WIDTH / 2, start=VENT_SLOT_START_ANGLE))
s3d.cut(base, vents)