import sand3d as s3d

HEIGHT = 40.0
OUTER_BOTTOM_RADIUS = 20.0
OUTER_TOP_RADIUS = 15.0
INNER_BOTTOM_RADIUS = 12.0
INNER_TOP_RADIUS = 7.0
WALL_CHAMFER = 1.0
BLIND_HOLE_DIAMETER = 8.0
BLIND_HOLE_DEPTH = 20.0
MOUNT_COUNT = 6
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_RADIUS = 16.0
RIB_COUNT = 4
RIB_THICKNESS = 2.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 30.0
RIB_OFFSET_ANGLE = 0.0

chamfer_z = HEIGHT - WALL_CHAMFER
outer_slope = (OUTER_BOTTOM_RADIUS - OUTER_TOP_RADIUS) / HEIGHT
inner_slope = (INNER_BOTTOM_RADIUS - INNER_TOP_RADIUS) / HEIGHT
outer_chamfer_radius = OUTER_BOTTOM_RADIUS - outer_slope * chamfer_z
inner_chamfer_radius = INNER_BOTTOM_RADIUS - inner_slope * chamfer_z
outer_top_chamfer_radius = OUTER_TOP_RADIUS - WALL_CHAMFER
inner_top_chamfer_radius = INNER_TOP_RADIUS + WALL_CHAMFER

body = s3d.revolve("Socket", [
    (OUTER_BOTTOM_RADIUS, 0),
    (outer_chamfer_radius, chamfer_z),
    (outer_top_chamfer_radius, HEIGHT),
    (inner_top_chamfer_radius, HEIGHT),
    (inner_chamfer_radius, chamfer_z),
    (INNER_BOTTOM_RADIUS, 0),
])

rib = s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT)
ribs = s3d.at(rib, x=0, y=RIB_WIDTH / 2, z=(HEIGHT - RIB_HEIGHT) / 2,
              on=s3d.ring(RIB_COUNT, OUTER_BOTTOM_RADIUS - RIB_THICKNESS / 2, start=RIB_OFFSET_ANGLE))
s3d.join(body, ribs)