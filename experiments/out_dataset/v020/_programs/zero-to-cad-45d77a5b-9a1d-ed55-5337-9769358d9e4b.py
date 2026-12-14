import sand3d as s3d

LEG_LENGTH_X = 80.0
LEG_LENGTH_Y = 60.0
OUTER_PROFILE_THICKNESS = 20.0
CHANNEL_WIDTH = 30.0
WALL_THICKNESS = 1.5
CHAMFER_DISTANCE = 0.8
HOLE_DIAMETER = 5.0
HOLE_SPACING = 15.0
STAGGER_OFFSET = 7.5
TAB_WIDTH = 12.0
TAB_HEIGHT = 5.0
TAB_THICKNESS = 2.0

outer = s3d.poly([(0, 0), (LEG_LENGTH_X, 0), (LEG_LENGTH_X, OUTER_PROFILE_THICKNESS), (OUTER_PROFILE_THICKNESS, OUTER_PROFILE_THICKNESS), (OUTER_PROFILE_THICKNESS, LEG_LENGTH_Y), (0, LEG_LENGTH_Y)])
channel = s3d.extrude("Channel", outer, CHANNEL_WIDTH)
inner_corner = OUTER_PROFILE_THICKNESS - WALL_THICKNESS
inner = s3d.poly([(WALL_THICKNESS, WALL_THICKNESS), (LEG_LENGTH_X - WALL_THICKNESS, WALL_THICKNESS), (LEG_LENGTH_X - WALL_THICKNESS, inner_corner), (inner_corner, inner_corner), (inner_corner, LEG_LENGTH_Y - WALL_THICKNESS), (WALL_THICKNESS, LEG_LENGTH_Y - WALL_THICKNESS)])
cavity = s3d.at(s3d.extrude("Cavity", inner, CHANNEL_WIDTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(channel, cavity)
s3d.chamfer(channel, CHAMFER_DISTANCE, angle=30)
tab = s3d.at(s3d.extrude("Mounting tab", s3d.rect(TAB_WIDTH, TAB_THICKNESS), TAB_HEIGHT), x=OUTER_PROFILE_THICKNESS / 2, y=LEG_LENGTH_Y / 2)
s3d.join(channel, tab)
vertical_holes = [s3d.Frame((8.5, y, CHANNEL_WIDTH / 2)) for y in (9.0, 24.0, 39.0, 54.0)]
horizontal_holes = [s3d.Frame((9.0, 8.5, CHANNEL_WIDTH / 2)), s3d.Frame((24.0, 16.0, CHANNEL_WIDTH / 2)), s3d.Frame((39.0, 8.5, CHANNEL_WIDTH / 2)), s3d.Frame((54.0, 16.0, CHANNEL_WIDTH / 2)), s3d.Frame((69.0, 8.5, CHANNEL_WIDTH / 2))]
s3d.hole(channel, HOLE_DIAMETER, on=vertical_holes + horizontal_holes)
s3d.transform(channel, x=-LEG_LENGTH_X / 2, y=-LEG_LENGTH_Y / 2)