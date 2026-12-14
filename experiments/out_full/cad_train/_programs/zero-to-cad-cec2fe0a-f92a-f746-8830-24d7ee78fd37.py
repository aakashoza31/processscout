import sand3d as s3d
import math

WIDTH = 80.0
LENGTH = 80.0
OUTER_THICKNESS = 12.0
WALL_THICKNESS = 2.0
ARM_WIDTH = 12.0
CROSS_EXTENT = 60.0
FRAME_HEIGHT = 6.0
SCREW_DIA = 4.0
CSK_DIA = 7.0
CSK_ANGLE = 82.0
CHAMFER_SIZE = 0.5

base = s3d.extrude("base", s3d.rect(WIDTH, LENGTH, chamfer=CHAMFER_SIZE), OUTER_THICKNESS)
cavity = s3d.extrude("cavity", s3d.rect(WIDTH - 2 * WALL_THICKNESS, LENGTH - 2 * WALL_THICKNESS, chamfer=CHAMFER_SIZE), OUTER_THICKNESS - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(base, cavity)
vertical_arm = s3d.box("vertical_arm", ARM_WIDTH, CROSS_EXTENT, FRAME_HEIGHT)
vertical_arm = s3d.at(vertical_arm, z=OUTER_THICKNESS)
horizontal_arm = s3d.box("horizontal_arm", CROSS_EXTENT, ARM_WIDTH, FRAME_HEIGHT)
horizontal_arm = s3d.at(horizontal_arm, z=OUTER_THICKNESS)
s3d.join(base, vertical_arm, horizontal_arm)
hole_frames = (s3d.ring(4, 30.0) + s3d.ring(4, 30.0, start=45.0))
hole_frames = [frame.move(z=OUTER_THICKNESS + FRAME_HEIGHT) for frame in hole_frames]
s3d.hole(base, SCREW_DIA, on=hole_frames, csk=(CSK_DIA, CSK_ANGLE))