import sand3d as s3d

OUTER_WIDTH = 30.0
OUTER_HEIGHT = 20.0
CHANNEL_LENGTH = 80.0
WALL_THICKNESS = 1.5
OUTER_FILLET_RADIUS = 2.0
HOLE_DIAMETER = 3.2
HOLE_SPACING_X = 10.0
HOLE_SPACING_Y = 5.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 6.0
RIB_DEPTH = 2.0
PROFILE_STEP = 5.0

profile = s3d.poly([(-OUTER_WIDTH/2, -OUTER_HEIGHT/2), (-OUTER_WIDTH/2, OUTER_HEIGHT/2), (OUTER_WIDTH/2-PROFILE_STEP, OUTER_HEIGHT/2), (OUTER_WIDTH/2-PROFILE_STEP, OUTER_HEIGHT/2-PROFILE_STEP), (OUTER_WIDTH/2, OUTER_HEIGHT/2-PROFILE_STEP), (OUTER_WIDTH/2, -OUTER_HEIGHT/2)])
channel = s3d.extrude("Channel", profile, CHANNEL_LENGTH)
channel = s3d.shell(channel, WALL_THICKNESS)
channel = s3d.fillet(channel, OUTER_FILLET_RADIUS, edges="side")
centroid_x = -0.769
centroid_y = -0.769
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH), x=centroid_x, y=centroid_y, z=CHANNEL_LENGTH)
s3d.join(channel, rib)
hole_frames = s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y, on=s3d.Frame((centroid_x, centroid_y, CHANNEL_LENGTH)))
s3d.hole(channel, HOLE_DIAMETER, on=hole_frames)