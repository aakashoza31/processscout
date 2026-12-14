import sand3d as s3d

INLET_LENGTH = 80.0
INLET_WIDTH = 30.0
INLET_HEIGHT = 20.0
FLANGE_LENGTH = 15.0
WALL_THICKNESS = 3.0
CHANNEL_DIAMETER = 10.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 5.0
POCKET_WIDTH = 12.0
POCKET_DEPTH = 6.0

body = s3d.extrude("inlet body", s3d.poly([(-40.0, 0.0), (-40.0, 20.0), (-25.0, 20.0), (-25.0, 17.0), (40.0, 17.0), (40.0, 0.0)]), INLET_WIDTH, on=s3d.Frame((0, 15, 0), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.fillet(body, FILLET_RADIUS, edges="side")
s3d.pocket(body, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=9.0, on=s3d.Frame((0, -3, 17), normal=(0, 0, 1)))
channel = s3d.at(s3d.cylinder("channel cutter", CHANNEL_DIAMETER, INLET_LENGTH), rx=0, ry=90, x=-40, y=-15, z=10)
s3d.cut(body, channel)
s3d.hole(body, MOUNT_HOLE_DIAMETER, depth=INLET_HEIGHT+WALL_THICKNESS, on=s3d.grid(2, 2, 65.0, 15.0).move(y=-15, z=17))
s3d.chamfer(body, CHAMFER_DISTANCE, edges="all", angle=65.0)