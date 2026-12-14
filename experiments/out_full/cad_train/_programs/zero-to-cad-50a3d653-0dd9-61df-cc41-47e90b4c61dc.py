import sand3d as s3d
HOUSING_WIDTH = 80.0
HOUSING_HEIGHT = 30.0
HOUSING_LENGTH = 100.0
WALL_THICKNESS = 2.0
RIB_WIDTH = 6.0
RIB_SPACING = 15.0
RIB_HEIGHT = 10.0
FILLET_RADIUS = 1.0
MOUNTING_HOLE_DIA = 3.0
MOUNTING_HOLE_SPACING = 30.0
CHANNEL_DEPTH = 8.0
CHANNEL_OFFSET = 10.0
NOTCH_WIDTH = 20.0
NOTCH_HEIGHT = 5.0

def channel_profile(width, height, length, channel_width, channel_y, notch_y, z):
    body = s3d.at(s3d.box("housing section", width, height, length), z=z)
    channel = s3d.at(s3d.box("channel", channel_width, CHANNEL_DEPTH, length), y=channel_y, z=z)
    s3d.cut(body, channel)
    notch = s3d.at(s3d.box("notch", NOTCH_WIDTH, NOTCH_HEIGHT, length), y=notch_y, z=z)
    s3d.cut(body, notch)
    return body

result = channel_profile(HOUSING_WIDTH, HOUSING_HEIGHT, HOUSING_LENGTH, HOUSING_WIDTH - 2 * CHANNEL_OFFSET, -(HOUSING_HEIGHT / 2 - CHANNEL_DEPTH / 2), HOUSING_HEIGHT / 2 - NOTCH_HEIGHT / 2, 0)
inner_height = HOUSING_HEIGHT - 2 * WALL_THICKNESS
inner_width = HOUSING_WIDTH - 2 * WALL_THICKNESS
inner_length = HOUSING_LENGTH - 2 * WALL_THICKNESS
inner = channel_profile(inner_width, inner_height, inner_length, inner_width - 2 * CHANNEL_OFFSET, -(inner_height / 2 - CHANNEL_DEPTH / 2), inner_height / 2 - NOTCH_HEIGHT / 2, WALL_THICKNESS)
s3d.cut(result, inner)
rib = s3d.box("rib", WALL_THICKNESS, RIB_HEIGHT, RIB_WIDTH)
rib_frames = [s3d.Frame((-39, 0, 10)), s3d.Frame((39, 0, 10)), s3d.Frame((-39, 0, 25)), s3d.Frame((39, 0, 25)), s3d.Frame((-39, 0, 40)), s3d.Frame((39, 0, 40)), s3d.Frame((-39, 0, 55)), s3d.Frame((39, 0, 55)), s3d.Frame((-39, 0, 70)), s3d.Frame((39, 0, 70)), s3d.Frame((-39, 0, 85)), s3d.Frame((39, 0, 85))]
ribs = s3d.at(rib, on=rib_frames)
s3d.join(result, ribs)
front = s3d.Frame((0, 0, HOUSING_LENGTH / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(result, MOUNTING_HOLE_DIA, on=s3d.grid(3, 1, MOUNTING_HOLE_SPACING, on=front), depth=HOUSING_HEIGHT + 2 * WALL_THICKNESS)