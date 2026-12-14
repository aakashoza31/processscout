import sand3d as s3d

OUTER_DIAMETER = 30.0
INNER_DIAMETER = 8.0
COLLAR_THICKNESS = 12.0
GROOVE_WIDTH = 3.0
GROOVE_DEPTH = 2.0
GROOVE_FILLET = 0.4
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SETBACK = 2.0
OUTER_CHAMFER = 0.6
COUNTERBORE_DIAMETER = 3.0
COUNTERBORE_DEPTH = 3.0
RELIEF_DEPTH = 2.0
RELIEF_WIDTH_FACTOR = 0.6
RELIEF_HEIGHT_FACTOR = 0.4
SET_SCREW_WIDTH = 1.0
SET_SCREW_LENGTH = 5.0
SET_SCREW_DEPTH = 1.5

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
hole_center_radius = outer_radius - MOUNT_HOLE_SETBACK - MOUNT_HOLE_DIAMETER / 2
relief_width = OUTER_DIAMETER * RELIEF_WIDTH_FACTOR
relief_height = COLLAR_THICKNESS * RELIEF_HEIGHT_FACTOR
groove_radius = inner_radius + GROOVE_DEPTH
cutter_extra = OUTER_CHAMFER + GROOVE_FILLET

part = s3d.cylinder("Collar", OUTER_DIAMETER, COLLAR_THICKNESS)
s3d.hole(part, INNER_DIAMETER, depth=COLLAR_THICKNESS + 2 * cutter_extra)
groove = s3d.cylinder("Groove cutter", groove_radius * 2, GROOVE_WIDTH)
s3d.cut(part, s3d.at(groove, z=(COLLAR_THICKNESS - GROOVE_WIDTH) / 2))
hole_frames = s3d.grid(2, 1, 2 * hole_center_radius, on=s3d.Frame((0, 0, COLLAR_THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=hole_frames)
counterbore_frame = s3d.Frame((0, outer_radius - COUNTERBORE_DEPTH / 2, 0), normal=(1, 0, 0), up=(0, 1, 0))
s3d.hole(part, COUNTERBORE_DIAMETER, depth=COUNTERBORE_DEPTH, on=counterbore_frame)
s3d.pocket(part, s3d.rect(relief_width, relief_height), depth=RELIEF_DEPTH + cutter_extra, on=part.face("top"))
s3d.soften(part, GROOVE_FILLET, angle=30)