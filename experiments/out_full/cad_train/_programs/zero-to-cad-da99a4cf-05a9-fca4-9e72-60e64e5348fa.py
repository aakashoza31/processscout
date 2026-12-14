import sand3d as s3d
OVERALL_THICKNESS = 15.0
ARM_LENGTH = 40.0
ARM_WIDTH = 12.0
CENTER_WIDTH = 20.0
CAVITY_DIAMETER = 8.0
RIB_DEPTH = 4.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 6.0
RIB_SPACING = 6.0
SET_SCREW_HOLE_DIAMETER = 4.0
SET_SCREW_HOLE_OFFSET = 6.0
CHAMFER_DISTANCE = 0.8

body = s3d.box("cross", CENTER_WIDTH, CENTER_WIDTH, OVERALL_THICKNESS)
body = s3d.join(body, s3d.at(s3d.box("arm", ARM_LENGTH, ARM_WIDTH, OVERALL_THICKNESS), x=CENTER_WIDTH / 2 + ARM_LENGTH / 2))
body = s3d.join(body, s3d.at(s3d.box("arm", ARM_LENGTH, ARM_WIDTH, OVERALL_THICKNESS), x=-(CENTER_WIDTH / 2 + ARM_LENGTH / 2)))
body = s3d.join(body, s3d.at(s3d.box("arm", ARM_WIDTH, ARM_LENGTH, OVERALL_THICKNESS), y=CENTER_WIDTH / 2 + ARM_LENGTH / 2))
body = s3d.join(body, s3d.at(s3d.box("arm", ARM_WIDTH, ARM_LENGTH, OVERALL_THICKNESS), y=-(CENTER_WIDTH / 2 + ARM_LENGTH / 2)))
s3d.chamfer(body, CHAMFER_DISTANCE, edges="side")
s3d.hole(body, CAVITY_DIAMETER)

rib_count = int((ARM_WIDTH - RIB_SPACING) // RIB_SPACING) + 1
rib_transverse_offset = RIB_SPACING * (rib_count - 1) / 2
rib_x = s3d.box("rib template", RIB_DEPTH, RIB_WIDTH, RIB_HEIGHT)
rib_y = s3d.box("rib template", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT)
arm_outer = CENTER_WIDTH / 2 + ARM_LENGTH
for x_sign in [-1, 1]:
    for transverse in [-rib_transverse_offset, rib_transverse_offset]:
        body = s3d.join(body, s3d.at(s3d.copy(rib_x), x=x_sign * (arm_outer + RIB_DEPTH / 2), y=transverse))
        body = s3d.join(body, s3d.at(s3d.copy(rib_y), x=transverse, y=x_sign * (arm_outer + RIB_DEPTH / 2)))
s3d.delete(rib_x)
s3d.delete(rib_y)

cutter_length = ARM_LENGTH + CENTER_WIDTH + RIB_DEPTH * 2
for x_start in [RIB_DEPTH + CENTER_WIDTH / 2 - ARM_LENGTH / 2, RIB_DEPTH - CENTER_WIDTH / 2 - ARM_LENGTH / 2]:
    for z_offset in [-ARM_WIDTH / 3, ARM_WIDTH / 3]:
        tool = s3d.at(s3d.cylinder("x bore tool", SET_SCREW_HOLE_DIAMETER, cutter_length), x=x_start, z=OVERALL_THICKNESS / 2 + z_offset, ry=90)
        body = s3d.cut(body, tool)
        s3d.delete(tool)
for y_start in [RIB_DEPTH + CENTER_WIDTH / 2 - ARM_LENGTH / 2, RIB_DEPTH - CENTER_WIDTH / 2 - ARM_LENGTH / 2]:
    for z_offset in [-ARM_WIDTH / 3, ARM_WIDTH / 3]:
        tool = s3d.at(s3d.cylinder("y bore tool", SET_SCREW_HOLE_DIAMETER, cutter_length), y=y_start, z=OVERALL_THICKNESS / 2 + z_offset, rx=-90)
        body = s3d.cut(body, tool)
        s3d.delete(tool)