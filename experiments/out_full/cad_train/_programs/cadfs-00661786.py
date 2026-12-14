import sand3d as s3d

BAR_WIDTH = 5.0
BAR_LENGTH = 150.0
BAR_THICKNESS = 5.0
END_INNER_HALF_WIDTH = 2.5
END_OUTER_HALF_WIDTH = 7.5
END_NECK_LENGTH = 3.5
END_LENGTH = 13.5
END_ARM_WIDTH = 3.0
END_ARM_START = 78.5
END_ARM_END = 88.5
HOLE_RADIUS = 1.5
HOLE_Y = (END_ARM_START + END_ARM_END) / 2.0
HOLE_Z = BAR_THICKNESS / 2.0
CHAMFER_WIDTH = 0.8

part = s3d.box("strap", BAR_WIDTH, BAR_LENGTH, BAR_THICKNESS)
neck = s3d.box("end neck", END_OUTER_HALF_WIDTH * 2.0, END_NECK_LENGTH, BAR_THICKNESS)
arm = s3d.box("end arm", END_ARM_WIDTH, END_ARM_END - END_ARM_START, BAR_THICKNESS)
part = s3d.join(part, s3d.at(s3d.copy(neck), y=BAR_LENGTH / 2.0 + END_NECK_LENGTH / 2.0), s3d.at(neck, y=-(BAR_LENGTH / 2.0 + END_NECK_LENGTH / 2.0)))
part = s3d.join(part, s3d.at(s3d.copy(arm), x=-END_OUTER_HALF_WIDTH + END_ARM_WIDTH / 2.0, y=(END_ARM_START + END_ARM_END) / 2.0), s3d.at(s3d.copy(arm), x=END_OUTER_HALF_WIDTH - END_ARM_WIDTH / 2.0, y=(END_ARM_START + END_ARM_END) / 2.0), s3d.at(s3d.copy(arm), x=-END_OUTER_HALF_WIDTH + END_ARM_WIDTH / 2.0, y=-(END_ARM_START + END_ARM_END) / 2.0), s3d.at(arm, x=END_OUTER_HALF_WIDTH - END_ARM_WIDTH / 2.0, y=-(END_ARM_START + END_ARM_END) / 2.0))
s3d.hole(part, HOLE_RADIUS * 2.0, on=[s3d.Frame((x, y, HOLE_Z), normal=(1, 0, 0)) for x in (-END_OUTER_HALF_WIDTH + END_ARM_WIDTH / 2.0, END_OUTER_HALF_WIDTH - END_ARM_WIDTH / 2.0) for y in (HOLE_Y, -HOLE_Y)])
s3d.chamfer(part, CHAMFER_WIDTH, angle=35.0)