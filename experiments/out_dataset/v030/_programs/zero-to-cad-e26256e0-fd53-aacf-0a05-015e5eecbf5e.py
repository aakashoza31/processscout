import sand3d as s3d

CHANNEL_LENGTH = 80
OVERALL_HEIGHT = 50
OVERALL_WIDTH = 30
WEB_THICKNESS = 4
FLANGE_THICKNESS = 5
FLANGE_OUTWARD = OVERALL_WIDTH - WEB_THICKNESS
CHAMFER_DIST = 1
HOLE_DIAMETER = 8
HOLE_DEPTH = 3
HOLE_SPACING = CHANNEL_LENGTH / 4
MOUNT_HOLE_DIAMETER = 12
CUTTER_CLEARANCE = CHAMFER_DIST

channel = s3d.extrude("channel", s3d.poly([(-15, -25), (-11, -25), (15, -25), (15, -20), (-11, -20), (-11, 20), (15, 20), (15, 25), (-11, 25), (-15, 25)]), CHANNEL_LENGTH)
s3d.chamfer(channel, CHAMFER_DIST, edges="side")
face = channel.face("+X")
s3d.hole(channel, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[face.move(x=-22.5, y=20), face.move(x=-22.5, y=40), face.move(x=-22.5, y=60), face.move(x=22.5, y=20), face.move(x=22.5, y=40), face.move(x=22.5, y=60)])
s3d.hole(channel, MOUNT_HOLE_DIAMETER, on=[face.move(x=-22.5, y=65), face.move(x=22.5, y=65)])