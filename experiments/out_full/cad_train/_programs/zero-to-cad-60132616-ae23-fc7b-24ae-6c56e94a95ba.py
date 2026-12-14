import sand3d as s3d

ARM_LENGTH = 80
ARM_WIDTH = 20
ARM_THICKNESS = 6
RIB_HEIGHT = 10
RIB_THICKNESS = 2
RIB_LENGTH = ARM_LENGTH * 0.6
PIVOT_HOLE_DIA = 8
PIVOT_HOLE_OFFSET = 18
CLIP_HOLE_DIA = 4
CLIP_HOLE_DEPTH = 5
CLIP_PATTERN_COUNT = 4
CLIP_SPACING = 12
CHAMFER_DIST = 0.5
POCKET_DEPTH = 3
POCKET_MARGIN = 2

base = s3d.extrude("arm", s3d.rect(ARM_LENGTH, ARM_WIDTH, chamfer=CHAMFER_DIST), ARM_THICKNESS)
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_LENGTH, RIB_THICKNESS, chamfer=CHAMFER_DIST), RIB_HEIGHT), z=ARM_THICKNESS)
s3d.join(base, rib)
pivot_x = -ARM_LENGTH / 2 + PIVOT_HOLE_OFFSET
s3d.hole(base, PIVOT_HOLE_DIA, on=(pivot_x, 0))
clip_x = -RIB_LENGTH / 2 + CLIP_SPACING + (CLIP_PATTERN_COUNT - 1) * CLIP_SPACING / 2
clips = s3d.grid(CLIP_PATTERN_COUNT, 1, CLIP_SPACING).move(x=clip_x)
s3d.hole(base, CLIP_HOLE_DIA, depth=CLIP_HOLE_DEPTH + ARM_THICKNESS / 2, on=clips)
pocket_tool = s3d.extrude("pocket tool", s3d.rect(ARM_LENGTH - 2 * POCKET_MARGIN, ARM_WIDTH - 2 * POCKET_MARGIN, chamfer=CHAMFER_DIST), POCKET_DEPTH + ARM_THICKNESS)
pocket_tool = s3d.at(pocket_tool, z=POCKET_DEPTH, rx=180)
s3d.cut(base, pocket_tool)
