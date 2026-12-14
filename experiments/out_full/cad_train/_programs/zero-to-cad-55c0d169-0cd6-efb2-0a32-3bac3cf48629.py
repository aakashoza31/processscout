import sand3d as s3d

OVERALL_ARM_LENGTH = 40.0
CENTRAL_SQUARE = 30.0
ARM_WIDTH = 20.0
THICKNESS = 10.0
SHAFT_RADIUS = 8.0
SHAFT_LENGTH = 25.0
SHAFT_OVERLAP = 2.0
HOLE_DIA = 6.0
HOLE_OFFSET = 10.0
HOLE_SPACING = 12.0
NUM_HOLES_PER_ARM = 2
CHAMFER_SIZE = 1.0

h = CENTRAL_SQUARE / 2
w = ARM_WIDTH / 2
L = OVERALL_ARM_LENGTH
profile = s3d.poly([(-h-L,-w),(-h-L,w),(-h,w),(-h,h),(-w,h),(-w,h+L),(w,h+L),(w,h),(h,h),(h,w),(h+L,w),(h+L,-w),(h,-w),(h,-h),(w,-h),(w,-h-L),(-w,-h-L),(-w,-h),(-h,-h),(-h,-w)], chamfer=CHAMFER_SIZE)
base = s3d.extrude("CrossBase", profile, THICKNESS)
shaft = s3d.at(s3d.cylinder("shaft", SHAFT_RADIUS*2, SHAFT_LENGTH+SHAFT_OVERLAP), z=THICKNESS-SHAFT_OVERLAP)
s3d.join(base, shaft)
s3d.hole(base, HOLE_DIA, on=s3d.grid(NUM_HOLES_PER_ARM, 1, HOLE_SPACING).move(x=-h-HOLE_OFFSET-HOLE_SPACING/2))
s3d.hole(base, HOLE_DIA, on=s3d.grid(NUM_HOLES_PER_ARM, 1, HOLE_SPACING).move(x=h+HOLE_OFFSET+HOLE_SPACING/2))
s3d.hole(base, HOLE_DIA, on=s3d.grid(1, NUM_HOLES_PER_ARM, 0, HOLE_SPACING).move(y=h+HOLE_OFFSET+HOLE_SPACING/2))
s3d.hole(base, HOLE_DIA, on=s3d.grid(1, NUM_HOLES_PER_ARM, 0, HOLE_SPACING).move(y=-h-HOLE_OFFSET-HOLE_SPACING/2))