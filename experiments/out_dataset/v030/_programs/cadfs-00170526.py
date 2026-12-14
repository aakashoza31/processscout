import sand3d as s3d

PLATE_WIDTH = 500.0
PLATE_LENGTH = 800.0
PLATE_THICKNESS = 5.0
PLATE_Y_MIN = -575.0
PLATE_Y_MAX = 225.0
RIB_HALF_WIDTH = 30.0
RIB_TOP_HALF_WIDTH = 20.0
RIB_SIDE_HEIGHT = 10.0
RIB_ROUND_RADIUS = 5.0
RIB_TOP_HEIGHT = 15.0
HOLE_RADIUS = 4.5
MOUNT_HOLE_RADIUS = 7.5
SLOT_HALF_WIDTH = 25.0
SLOT_LENGTH = 25.0
SLOT_CORNER_RADIUS = 5.0

plate = s3d.box("plate", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS)
rib_profile = s3d.poly([
    (-RIB_HALF_WIDTH, 0), (RIB_HALF_WIDTH, 0), (RIB_HALF_WIDTH, RIB_SIDE_HEIGHT),
    s3d.arc(center=(RIB_TOP_HALF_WIDTH, RIB_SIDE_HEIGHT), r=RIB_ROUND_RADIUS, start=0, end=90),
    (RIB_TOP_HALF_WIDTH, RIB_TOP_HEIGHT), (-RIB_TOP_HALF_WIDTH, RIB_TOP_HEIGHT),
    s3d.arc(center=(-RIB_TOP_HALF_WIDTH, RIB_SIDE_HEIGHT), r=RIB_ROUND_RADIUS, start=90, end=180),
])
rib = s3d.at(s3d.extrude("rib", rib_profile, RIB_TOP_HEIGHT), y=0, z=PLATE_THICKNESS)
s3d.join(plate, rib)
s3d.hole(plate, HOLE_RADIUS * 2, on=[s3d.Frame((x, y + 175, PLATE_THICKNESS)) for x, y in [(-217.5, 125.0), (-217.5, 15.0), (-132.5, 125.0), (-132.5, 15.0), (217.5, 125.0), (217.5, 15.0), (132.5, 125.0), (132.5, 15.0)]])
s3d.hole(plate, MOUNT_HOLE_RADIUS * 2, on=[s3d.Frame((-175, -286, PLATE_THICKNESS)), s3d.Frame((175, -286, PLATE_THICKNESS))])
slot = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_HALF_WIDTH * 2, SLOT_LENGTH, r=SLOT_CORNER_RADIUS), PLATE_THICKNESS + 20), z=-10)
s3d.cut(plate, s3d.at(s3d.copy(slot), x=-175, y=-286), s3d.at(slot, x=175, y=-286))