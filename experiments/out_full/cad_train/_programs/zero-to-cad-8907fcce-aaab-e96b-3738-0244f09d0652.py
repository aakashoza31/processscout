import sand3d as s3d
import math
JAW_LENGTH = 80.0
JAW_WIDTH = 40.0
JAW_THICKNESS = 8.0
HOLE_DIAMETER = 20.0
HOLE_FILLET_RADIUS = 5.0
EDGE_CHAMFER = 1.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0
RIB_SPACING = 10.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0
MOUNT_HOLE_SPACING = 20.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 30.0
RIB_MARGIN = 5.0

jaw = s3d.extrude("Jaw", s3d.rect(JAW_LENGTH, JAW_WIDTH, r=HOLE_FILLET_RADIUS), JAW_THICKNESS)
ribs = s3d.at(s3d.box("Rib", JAW_WIDTH - 2 * RIB_MARGIN, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(7, 1, RIB_SPACING), z=-RIB_HEIGHT / 2)
s3d.join(jaw, ribs)
s3d.hole(jaw, HOLE_DIAMETER)
s3d.hole(jaw, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 3, JAW_LENGTH - 2 * MOUNT_HOLE_OFFSET, MOUNT_HOLE_SPACING))
slot_center_y = -JAW_WIDTH / 2 + SLOT_WIDTH / 2 + 5
slot_tool = s3d.at(s3d.box("Rear slot", SLOT_LENGTH, SLOT_WIDTH, JAW_THICKNESS + RIB_HEIGHT), y=slot_center_y, z=-RIB_HEIGHT)
s3d.cut(jaw, slot_tool)
s3d.chamfer(jaw, EDGE_CHAMFER, angle=45, edges="top")