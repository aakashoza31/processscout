import sand3d as s3d

PLATE_WIDTH = 80
PLATE_HEIGHT = 60
PLATE_THICKNESS = 5
PLATE_CHAMFER = 0.8
HINGE_RADIUS = 10
HINGE_OFFSET_Z = 0
SLOT_DEPTH = 10
SLOT_HEIGHT = 20
TAB_WIDTH = 10
TAB_HEIGHT = 10
ARM_WIDTH = 30
ARM_HEIGHT = 40
ARM_THICKNESS = 5
HOLE_DIAMETER = 4
HEAD_DIAMETER = 8
HEAD_ANGLE = 90
HOLE_SPACING = 50
HOLE_OFFSET_Z = 0

plate = s3d.at(s3d.box("Back plate", PLATE_WIDTH, PLATE_THICKNESS, PLATE_HEIGHT), x=-17.5, y=0)
s3d.chamfer(plate, PLATE_CHAMFER, angle=45)
hinge = s3d.at(s3d.cylinder("Hinge", 2 * HINGE_RADIUS, PLATE_THICKNESS), rx=90, x=PLATE_WIDTH / 2 - 17.5, y=2.5, z=PLATE_HEIGHT / 2 + HINGE_OFFSET_Z)
s3d.join(plate, hinge)
arm_center_x = PLATE_WIDTH / 2 + ARM_THICKNESS / 2 + ARM_WIDTH / 2 - 17.5
arm = s3d.at(s3d.box("Latch arm", ARM_WIDTH, ARM_THICKNESS, ARM_HEIGHT), x=arm_center_x, y=0, z=PLATE_HEIGHT / 2 + HINGE_OFFSET_Z - ARM_HEIGHT / 2)
s3d.join(plate, arm)
outer_edge_x = PLATE_WIDTH / 2 + ARM_THICKNESS / 2 + ARM_WIDTH - 17.5
slot_center_x = outer_edge_x - SLOT_DEPTH / 2
slot_tool = s3d.at(s3d.box("Latch slot", SLOT_DEPTH, ARM_THICKNESS + 2, SLOT_HEIGHT), x=slot_center_x, y=0, z=PLATE_HEIGHT / 2 + HINGE_OFFSET_Z - ARM_HEIGHT / 2)
s3d.cut(plate, slot_tool)
tab_center_x = PLATE_WIDTH / 2 + ARM_THICKNESS + ARM_WIDTH - TAB_WIDTH / 2 - 17.5
tab_center_z = PLATE_HEIGHT / 2 + HINGE_OFFSET_Z - TAB_HEIGHT / 2
tab = s3d.at(s3d.box("Latch tab", TAB_WIDTH, ARM_THICKNESS, TAB_HEIGHT), x=tab_center_x, y=0, z=tab_center_z)
s3d.join(plate, tab)
mount_frames = s3d.grid(2, 1, HOLE_SPACING, on=s3d.Frame((0, -PLATE_THICKNESS / 2, PLATE_HEIGHT / 2 + HOLE_OFFSET_Z), normal=(0, -1, 0))).move(x=-17.5)
s3d.hole(plate, HOLE_DIAMETER, on=mount_frames, depth=PLATE_WIDTH, csk=(HEAD_DIAMETER, HEAD_ANGLE))