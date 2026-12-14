import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
WEB_THICKNESS = 6.0
FILLET_RADIUS = 3.0
SET_SCREW_DIAMETER = 5.0
SET_SCREW_DEPTH = 10.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 15.0
RIB_DEPTH = 4.0
RIB_MARGIN = 3.0
RIB_HEIGHT = 8.0
RIB_SPACING = 15.0
CHAMFER_SIZE = 1.0

rib_span = ARM_WIDTH - 2 * RIB_MARGIN
num_ribs = int((ARM_LENGTH - 2 * RIB_SPACING) / RIB_SPACING) + 1

web = s3d.extrude("web", s3d.rect(ARM_LENGTH, ARM_WIDTH), WEB_THICKNESS, both=True)
s3d.fillet(web, FILLET_RADIUS, edges="top")
s3d.chamfer(web, CHAMFER_SIZE, edges="side")
s3d.hole(web, SET_SCREW_DIAMETER, depth=SET_SCREW_DEPTH, on=(0, 0))
s3d.hole(web, MOUNT_HOLE_DIAMETER, on=[(-ARM_LENGTH / 2 + MOUNT_HOLE_OFFSET, 0), (ARM_LENGTH / 2 - MOUNT_HOLE_OFFSET, 0)])

rib = s3d.box("rib", RIB_DEPTH, rib_span, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(num_ribs, 1, RIB_SPACING).move(z=-WEB_THICKNESS / 2 - RIB_HEIGHT))
s3d.join(web, ribs)
s3d.transform(web, z=WEB_THICKNESS / 2 + RIB_HEIGHT)
