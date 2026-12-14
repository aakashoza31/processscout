import sand3d as s3d

OUTER_RADIUS = 45.0
TOTAL_HEIGHT = 80.0
THICKNESS = 5.0
INLET_HEIGHT = 20.0
INLET_BOTTOM_RADIUS = 12.0
INLET_TOP_RADIUS = 30.0
CHAMFER_SIZE = 1.5
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_RADIUS = 30.0
RIB_RADIUS = 15.0
RIB_HEIGHT = 10.0
RIB_OFFSET_Z = TOTAL_HEIGHT - INLET_HEIGHT - 5.0

shell = s3d.cylinder("shell", 2 * OUTER_RADIUS, TOTAL_HEIGHT)
s3d.chamfer(shell, CHAMFER_SIZE, edges="top bottom", angle=30)
cavity = s3d.at(s3d.extrude("cavity", s3d.circle(2 * (INLET_BOTTOM_RADIUS - THICKNESS)), INLET_HEIGHT + THICKNESS, taper=0), z=0)
# The cavity is a tapered conical cut from z=60 through the top.
s3d.delete(cavity)
cavity = s3d.revolve("cavity", [(0, 0), (INLET_BOTTOM_RADIUS - THICKNESS, 0), (INLET_TOP_RADIUS - THICKNESS, INLET_HEIGHT + THICKNESS), (0, INLET_HEIGHT + THICKNESS)])
s3d.transform(cavity, z=TOTAL_HEIGHT - INLET_HEIGHT)
s3d.cut(shell, cavity)
s3d.hole(shell, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))
rib = s3d.at(s3d.cylinder("rib", 2 * RIB_RADIUS, RIB_HEIGHT), z=RIB_OFFSET_Z)
s3d.join(shell, rib)
