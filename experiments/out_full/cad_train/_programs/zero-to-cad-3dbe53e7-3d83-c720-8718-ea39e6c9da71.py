import sand3d as s3d

OUTER_RADIUS = 30.0
WALL_THICKNESS = 3.0
BOTTOM_THICKNESS = 5.0
TOP_THICKNESS = 4.0
CAP_HEIGHT = 40.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.5
HEX_FLAT_DIAMETER = 12.0
HEX_DEPTH = 8.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_RADIUS = OUTER_RADIUS - WALL_THICKNESS - 5.0

outer = s3d.cylinder("cap", OUTER_RADIUS * 2, CAP_HEIGHT)
flange = s3d.cylinder("flange", (OUTER_RADIUS + 8.0) * 2, BOTTOM_THICKNESS / 2)
s3d.join(outer, flange)
s3d.fillet(outer, FILLET_RADIUS, edges="all")
cavity = s3d.cylinder("cavity", (OUTER_RADIUS - WALL_THICKNESS) * 2, CAP_HEIGHT - BOTTOM_THICKNESS - TOP_THICKNESS)
s3d.at(cavity, z=BOTTOM_THICKNESS)
s3d.cut(outer, cavity)
s3d.pocket(outer, s3d.polygon(6, HEX_FLAT_DIAMETER), HEX_DEPTH, on=outer.face("top"))
s3d.hole(outer, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))

rib = s3d.box("rib", 2.0, (CAP_HEIGHT - BOTTOM_THICKNESS - TOP_THICKNESS) / 2, WALL_THICKNESS)
rib = s3d.at(rib, x=OUTER_RADIUS - WALL_THICKNESS / 2, y=0, z=BOTTOM_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(6, 0).turn())
s3d.join(outer, ribs)
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=30)