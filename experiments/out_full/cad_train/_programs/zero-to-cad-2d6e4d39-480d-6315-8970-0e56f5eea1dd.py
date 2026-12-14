import sand3d as s3d

CHANNEL_LENGTH = 100.0
CHANNEL_WIDTH = 40.0
CHANNEL_HEIGHT = 30.0
WALL_THICKNESS = 3.0
RECESS_DEPTH = 15.0
RECESS_MARGIN = 5.0
SENSOR_HOLE_DIA = 5.0
SENSOR_HOLE_OFFSET = 12.0
CHAMFER_SIZE = 1.0
RIB_HEIGHT = 4.0
RIB_THICK = 2.0
RIB_SPACING = 20.0

channel = s3d.box("Channel", CHANNEL_LENGTH, CHANNEL_WIDTH, CHANNEL_HEIGHT)
interior = s3d.at(s3d.box("Interior", CHANNEL_LENGTH - 2 * WALL_THICKNESS, CHANNEL_WIDTH - 2 * WALL_THICKNESS, CHANNEL_HEIGHT - WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(channel, interior)
s3d.chamfer(channel, CHAMFER_SIZE, edges="side")
recess = s3d.box("Recess", CHANNEL_LENGTH - 2 * RECESS_MARGIN, CHANNEL_WIDTH - 2 * RECESS_MARGIN, RECESS_DEPTH)
s3d.cut(channel, recess)
sensor_face = s3d.Frame((0, -CHANNEL_WIDTH / 2, SENSOR_HOLE_OFFSET), normal=(0, 1, 0))
s3d.hole(channel, SENSOR_HOLE_DIA, depth=CHANNEL_WIDTH / 2 + 1, on=sensor_face)
rib_count = int(((CHANNEL_LENGTH - 2 * WALL_THICKNESS - RIB_THICK) // RIB_SPACING) + 1)
rib_tool = s3d.box("Rib", CHANNEL_LENGTH - 2 * WALL_THICKNESS, RIB_THICK, RIB_HEIGHT)
ribs = s3d.at(rib_tool, on=s3d.grid(rib_count, 1, RIB_SPACING).move(x=(rib_count - 1) * RIB_SPACING / 2), z=WALL_THICKNESS)
s3d.join(channel, ribs)