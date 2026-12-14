import sand3d as s3d

ARM_LENGTH = 70.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 8.0
BODY_THICKNESS = 10.0
CORNER_FILLET = 0.8
CHAMFER_DIST = 0.3
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 12.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 12.0

body = s3d.box("Parametric L body", ARM_LENGTH, ARM_WIDTH, BODY_THICKNESS)
end = s3d.at(s3d.box("Vertical end", ARM_THICKNESS, ARM_WIDTH + ARM_THICKNESS, BODY_THICKNESS), x=-ARM_LENGTH / 2 + ARM_THICKNESS / 2)
s3d.join(body, end)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, BODY_THICKNESS / 2), x=-ARM_LENGTH / 2 + ARM_THICKNESS, y=-ARM_WIDTH / 2 + 1, z=0)
s3d.join(body, rib)
s3d.fillet(body, CORNER_FILLET, edges="side")
s3d.chamfer(body, CHAMFER_DIST, edges="top")
centroid_x = ARM_THICKNESS ** 2 * (-ARM_LENGTH / 2 + ARM_THICKNESS / 2) / (ARM_LENGTH * ARM_WIDTH + ARM_THICKNESS ** 2)
hole_x_left = -ARM_LENGTH / 2 + HOLE_OFFSET + centroid_x
hole_x_right = ARM_LENGTH / 2 - HOLE_OFFSET + centroid_x
hole_y = ARM_WIDTH / 2 - HOLE_OFFSET
s3d.hole(body, HOLE_DIAMETER, on=[(hole_x_left, hole_y), (hole_x_left, -hole_y), (hole_x_right, hole_y), (hole_x_right, -hole_y)])