import sand3d as s3d

CLIP_LENGTH = 80.0
CLIP_HEIGHT = 20.0
CLIP_DEPTH = 10.0
WALL_THICKNESS = 3.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 4.0
TAP_DIAMETER = 5.0
TAP_DEPTH = 6.0
CHAMFER_DISTANCE = 1.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = 2.0

clip = s3d.box("clip", CLIP_LENGTH, CLIP_HEIGHT, CLIP_DEPTH)
s3d.pocket(clip, s3d.rect(GROOVE_WIDTH, CLIP_DEPTH), depth=GROOVE_DEPTH, on=clip.face("top"))
end_face = s3d.Frame((CLIP_LENGTH / 2, 0, CLIP_DEPTH / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(clip, TAP_DIAMETER, depth=TAP_DEPTH, on=end_face)
s3d.chamfer(clip, CHAMFER_DISTANCE, edges="side")
rib = s3d.at(s3d.box("rib", CLIP_LENGTH, RIB_HEIGHT, RIB_THICKNESS), y=-CLIP_HEIGHT / 2 - RIB_HEIGHT / 2, z=RIB_THICKNESS / 2)
s3d.join(clip, rib)