import sand3d as s3d

LENGTH = 80.0
WIDTH = 40.0
THICKNESS = 8.0
RIB_WIDTH = 48.0
RIB_BASE_DEPTH = 20.0
RIB_HEIGHT = 4.0
RIB_STEP_WIDTH = 30.0
RIB_STEP_DEPTH = 12.0
RIB_STEP_HEIGHT = 2.0
COUNTERBORE_DIAMETER = 6.0
COUNTERBORE_DEPTH = 4.0
COUNTERBORE_OFFSET_Y = 0.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 30.0
EDGE_CHAMFER = 0.8

base = s3d.box("base", LENGTH, WIDTH, THICKNESS)
rib_base = s3d.at(s3d.box("rib base", RIB_WIDTH, RIB_BASE_DEPTH, RIB_HEIGHT), z=THICKNESS)
rib_step = s3d.at(s3d.box("rib step", RIB_STEP_WIDTH, RIB_STEP_DEPTH, RIB_STEP_HEIGHT), z=THICKNESS + RIB_HEIGHT)
s3d.join(base, rib_base, rib_step)
end_face = s3d.Frame((LENGTH / 2, COUNTERBORE_OFFSET_Y, THICKNESS / 2), normal=(1, 0, 0))
s3d.hole(base, COUNTERBORE_DIAMETER, depth=COUNTERBORE_DEPTH, on=end_face)
mount_frames = [s3d.Frame((LENGTH / 2, -MOUNT_HOLE_SPACING / 2, THICKNESS / 2), normal=(1, 0, 0)), s3d.Frame((LENGTH / 2, MOUNT_HOLE_SPACING / 2, THICKNESS / 2), normal=(1, 0, 0))]
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=mount_frames)
s3d.chamfer(base, EDGE_CHAMFER, edges="side")