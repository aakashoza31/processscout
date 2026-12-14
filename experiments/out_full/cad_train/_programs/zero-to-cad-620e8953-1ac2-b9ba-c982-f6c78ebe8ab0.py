import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 40.0
OUTER_HEIGHT = 15.0
WALL_THICKNESS = 1.5
RIB_HEIGHT = 5.0
RIB_WIDTH = 8.0
RIB_THICKNESS = 2.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 8.0
SNAP_THICKNESS = 1.2
SNAP_OVERLAP = 0.6
CHAMFER_SIZE = 0.5

body = s3d.box("Enclosure", OUTER_LENGTH, OUTER_WIDTH, OUTER_HEIGHT)
cavity = s3d.at(s3d.box("Cavity cutter", OUTER_LENGTH - 2 * WALL_THICKNESS, OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT + WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
rib = s3d.at(s3d.box("Interior rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=-(OUTER_LENGTH / 2 - WALL_THICKNESS - RIB_WIDTH / 2), z=WALL_THICKNESS)
s3d.join(body, rib)
slot = s3d.at(s3d.box("Side slot cutter", SLOT_WIDTH, OUTER_WIDTH + 2 * WALL_THICKNESS, SLOT_HEIGHT), z=WALL_THICKNESS + SLOT_HEIGHT / 2 - SLOT_HEIGHT / 2)
s3d.cut(body, slot)
s3d.chamfer(body, CHAMFER_SIZE, angle=30)
cover = s3d.at(s3d.box("Cover", OUTER_LENGTH - 2 * WALL_THICKNESS, OUTER_WIDTH - 2 * WALL_THICKNESS, SNAP_THICKNESS), z=OUTER_HEIGHT)
long_tab = s3d.at(s3d.box("Cover long tab", OUTER_LENGTH - 2 * WALL_THICKNESS, SNAP_OVERLAP, SNAP_OVERLAP), z=OUTER_HEIGHT - SNAP_OVERLAP)
s3d.join(cover, long_tab)
cross_tab = s3d.at(s3d.box("Cover cross tab", SNAP_OVERLAP, OUTER_WIDTH - 2 * WALL_THICKNESS, SNAP_OVERLAP), z=OUTER_HEIGHT - 2 * SNAP_OVERLAP)
s3d.join(cover, cross_tab)
s3d.join(body, cover)