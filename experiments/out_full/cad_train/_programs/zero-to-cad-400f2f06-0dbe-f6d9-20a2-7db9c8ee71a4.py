import sand3d as s3d

CLAMP_LENGTH = 80.0
CLAMP_WIDTH = 30.0
CLAMP_HEIGHT = 20.0
WALL_THICKNESS = 5.0
SHOULDER_WIDTH = 20.0
SHOULDER_HEIGHT = CLAMP_HEIGHT
TOE_RADIUS = 4.0
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 8.0
HOLE_OFFSET_FROM_END = 12.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 12.0
RIB_DEPTH = WALL_THICKNESS

start = s3d.at(s3d.rect(CLAMP_WIDTH, CLAMP_HEIGHT), on=s3d.Frame((-CLAMP_LENGTH / 2, 0, CLAMP_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)))
finish = s3d.at(s3d.rect(SHOULDER_WIDTH, CLAMP_HEIGHT), on=s3d.Frame((CLAMP_LENGTH / 2, 0, CLAMP_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)))
body = s3d.loft("ClampBody", start, finish)
body = s3d.fillet(body, TOE_RADIUS, edges="end")
body = s3d.chamfer(body, CHAMFER_DIST, edges="seam")
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(3, 1, (CLAMP_LENGTH - 2 * HOLE_OFFSET_FROM_END) / 2), depth=CLAMP_HEIGHT / 2)
rib = s3d.at(s3d.box("Rib", RIB_DEPTH, RIB_WIDTH, RIB_HEIGHT), x=0, y=CLAMP_WIDTH / 2 - WALL_THICKNESS / 2 - RIB_WIDTH / 2, z=0)
s3d.join(body, rib)