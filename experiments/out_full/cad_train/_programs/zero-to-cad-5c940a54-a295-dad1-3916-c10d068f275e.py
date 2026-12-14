import sand3d as s3d

BODY_DIAMETER = 60.0
BODY_HEIGHT = 80.0
INLET_DIAMETER = 30.0
STEP_DIAMETER = 40.0
STEP_DEPTH = 15.0
PROBE_HOLE_DIAMETER = 5.0
PROBE_HOLE_OFFSET = 20.0
CHAMFER_SIZE = 2.0
WALL_THICKNESS = 5.0
MOUNT_HOLE_DIAMETER = 4.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 25.0

body = s3d.cylinder("Valve body", BODY_DIAMETER, BODY_HEIGHT)
s3d.hole(body, INLET_DIAMETER)
s3d.pocket(body, s3d.circle(STEP_DIAMETER), depth=STEP_DEPTH, on=body.face("top"))
s3d.chamfer(body, CHAMFER_SIZE, edges="all", angle=30)
s3d.hole(body, PROBE_HOLE_DIAMETER, on=(PROBE_HOLE_OFFSET, 0))
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, WALL_THICKNESS), x=BODY_DIAMETER / 2 - WALL_THICKNESS - RIB_THICKNESS / 2, z=BODY_HEIGHT / 2)
other_rib = s3d.transform(s3d.copy(rib), mirror="x")
s3d.join(body, rib, other_rib)