import sand3d as s3d

OUTER_DIAMETER = 80.0
LENGTH = 70.0
WALL_THICKNESS = 5.0
INNER_DIAMETER = OUTER_DIAMETER - 2 * WALL_THICKNESS
OUTER_RADIUS = OUTER_DIAMETER / 2.0
INNER_RADIUS = INNER_DIAMETER / 2.0
GROOVE_WIDTH = 12.0
GROOVE_DEPTH = 2.0
GROOVE_POSITION = LENGTH / 2.0
SENSOR_HOLE_DIAMETER = 5.0
SENSOR_HOLE_OFFSET = 15.0
SENSOR_HOLE_POSITION = LENGTH / 2.0
CHAMFER_SIZE = 1.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 8.0
TAB_THICKNESS = 4.0
TAB_OFFSET = 10.0
RIB_COUNT = 3
CUTTER_EXTRA_DEPTH = 2.0

shell = s3d.revolve("shell", [
    (OUTER_RADIUS - CHAMFER_SIZE, 0),
    (OUTER_RADIUS, CHAMFER_SIZE),
    (OUTER_RADIUS, LENGTH - CHAMFER_SIZE),
    (OUTER_RADIUS - CHAMFER_SIZE, LENGTH),
    (INNER_RADIUS + CHAMFER_SIZE, LENGTH),
    (INNER_RADIUS, LENGTH - CHAMFER_SIZE),
    (INNER_RADIUS, CHAMFER_SIZE),
    (INNER_RADIUS + CHAMFER_SIZE, 0),
])

groove = s3d.cylinder("groove cutter", 2 * (INNER_RADIUS + GROOVE_DEPTH), GROOVE_WIDTH)
groove = s3d.at(groove, z=GROOVE_POSITION - GROOVE_WIDTH / 2.0)
s3d.cut(shell, groove)

sensor_cutter_depth = WALL_THICKNESS + CUTTER_EXTRA_DEPTH
sensor = s3d.cylinder("sensor cutter", SENSOR_HOLE_DIAMETER, sensor_cutter_depth)
sensor = s3d.at(sensor, x=OUTER_RADIUS - WALL_THICKNESS / 2.0, y=SENSOR_HOLE_OFFSET, z=SENSOR_HOLE_POSITION, ry=90)
s3d.cut(shell, sensor)

def mounting_tab(z):
    tab = s3d.box("mounting tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS)
    return s3d.at(tab, x=OUTER_RADIUS + TAB_THICKNESS / 2.0, z=z)

s3d.join(shell, mounting_tab(TAB_OFFSET), mounting_tab(LENGTH - TAB_OFFSET))

def interior_rib(z):
    rib = s3d.box("interior rib", WALL_THICKNESS, WALL_THICKNESS, WALL_THICKNESS)
    return s3d.at(rib, x=INNER_RADIUS - WALL_THICKNESS / 2.0, z=z)

rib_spacing = GROOVE_WIDTH / (RIB_COUNT + 1)
for rib_z in (GROOVE_POSITION - GROOVE_WIDTH / 2.0 + rib_spacing * 1.5, GROOVE_POSITION, GROOVE_POSITION + GROOVE_WIDTH / 2.0 - rib_spacing * 1.5):
    s3d.join(shell, interior_rib(rib_z))