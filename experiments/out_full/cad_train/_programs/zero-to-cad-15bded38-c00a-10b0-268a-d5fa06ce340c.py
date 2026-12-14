import sand3d as s3d

OUTER_DIAMETER = 70.0
INNER_DIAMETER = 40.0
HEIGHT = 50.0
RIB_START = 10.0
RIB_HEIGHT = 15.0
RIB_THICKNESS = 5.0
CHAMFER_DISTANCE = 5.0
VENT_DIAMETER = 10.0
MOUNT_HOLE_DIAMETER = 6.0
POCKET_WIDTH = 20.0
POCKET_LENGTH = 12.0
POCKET_DEPTH = 6.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
rib_outer_radius = inner_radius + RIB_THICKNESS
profile = [
    (inner_radius, 0),
    (inner_radius, RIB_START),
    (rib_outer_radius, RIB_START),
    (rib_outer_radius, RIB_START + RIB_HEIGHT),
    (inner_radius, RIB_START + RIB_HEIGHT),
    (inner_radius, HEIGHT - CHAMFER_DISTANCE),
    (inner_radius + CHAMFER_DISTANCE, HEIGHT),
    (outer_radius - CHAMFER_DISTANCE, HEIGHT),
    (outer_radius, HEIGHT - CHAMFER_DISTANCE),
    (outer_radius, 0),
]
part = s3d.revolve("Part", profile)
s3d.hole(part, VENT_DIAMETER, depth=OUTER_DIAMETER, on=s3d.Frame((0, 0, HEIGHT * 0.75), normal=(1, 0, 0)))